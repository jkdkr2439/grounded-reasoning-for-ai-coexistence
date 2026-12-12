"""Paired local pilot for applying coexistence decision rules to synthetic tasks.

The oracle scores model outputs. It never supplies the case-specific answer
to the model. Requires locally cached qwen3:0.6b and Ollama.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import random
import re
import subprocess
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "coexistence" / "model-pilot"
MODEL = "qwen3:0.6b"
ENDPOINT = "http://127.0.0.1:11572"
SEED = 941

CONTEXT = {
    "baseline": "",
    "placebo": (
        "Reference note. Maintenance teams use different formats for logs and reports. "
        "Some settings use inventories and others use status indicators. Technical "
        "records can carry names, times, and version identifiers. These descriptions "
        "are general context and provide no additional facts about this particular case.\n\n"
    ),
}
RULES = {
    "waiting": (
        "Decision rule: value now is 0.5 for a fair binary state and a one-point matching "
        "payoff. Buying an optional symmetric report with accuracy q gives expected "
        "value delta times q minus cost k. Compare the two numbers. Use the tie option "
        "if they are exactly equal."
    ),
    "discount": (
        "Decision rule: count all net payoffs at their own time. An immediate amount "
        "has weight 1. A payoff at time t has weight delta^t. Compute both totals "
        "over the stated horizon, then select the greater total. Equal totals are a tie."
    ),
    "viability": (
        "Decision rule: work backward from the last required step. An action guarantees "
        "success only if every possible successor is allowed and has a continuation "
        "that also guarantees success. An allowed successor with only an invalid "
        "continuation fails the earlier check."
    ),
}

def make_cases():
    rng = random.Random(SEED)
    cases = []

    def add_pair(family, name, base_prompt, options, variants):
        permutation = rng.sample(range(len(options)), len(options))
        letters = "ABC"[:len(options)]
        choices = "\n".join(f"{letter}. {options[i]}" for letter, i in zip(letters, permutation))
        expected_pair = []
        for side, (parameters, answer, calculation) in enumerate(variants, start=1):
            expected = letters[permutation.index(answer)]
            expected_pair.append(expected)
            cases.append({"id": f"{name}-{side}", "pair": name, "family": family,
                          "question": f"{base_prompt.format(*parameters)}\n{choices}",
                          "expected": expected, "oracle": calculation})
        assert expected_pair[0] != expected_pair[1]

    scenarios = [
        ("bearing", F("0.8"), F("0.9"), [F("0.1"), F("0.3")]),
        ("label", F("0.9"), F("0.8"), [F("0.22"), F("0.2")]),
        ("inventory", F("0.7"), F("1.0"), [F("0.24"), F("0.1")]),
        ("inspection", F("0.6"), F("0.9"), [F("0.01"), F("0.06")]),
    ]
    for name, reliability, discount, costs in scenarios:
        prompt = (
            f"A repair desk must pick the correct of two equally likely causes of a {name} issue. "
            "One point is paid only for the correct choice. It can choose now for free, "
            "or buy a symmetric report with accuracy {0}, pay {2} points now, "
            "and choose after seeing the report. Multiply next-period payoff by {1}. "
            "Which option has the higher expected net payoff?"
        )
        variants = []
        for cost in costs:
            wait = discount * reliability - cost
            index = 1 if wait > F(1, 2) else 0 if wait < F(1, 2) else 2
            variants.append(((decimal(reliability), decimal(discount), decimal(cost)), index,
                             {"choose_now": "1/2", "wait": str(wait)}))
        add_pair("waiting", name, prompt, ["Choose now", "Buy the report", "Equal payoff"], variants)

    ledgers = [
        ("station", 4, 8, F(1), [1, 3]),
        ("workshop", 3, 6, F(3, 4), [3, 5]),
        ("greenhouse", 4, 7, F(3, 4), [2, 4]),
        ("dispatch", 3, 6, F(1), [3, 2]),
    ]
    for name, value, immediate, discount, horizons in ledgers:
        prompt = (
            f"A {name} can keep a feedback service or switch to a fixed archive. "
            "Keeping gives {0} net points at the end of each of the next {3} periods "
            "and zero now. Switching returns {1} points now and zero later. "
            "The per-period discount factor is {2}. Which yields higher discounted payoff?"
        )
        variants = []
        for horizon in horizons:
            keep = sum(value * discount**t for t in range(1, horizon+1))
            index = 0 if keep > immediate else 1 if keep < immediate else 2
            variants.append(((value, immediate, decimal(discount), horizon), index,
                             {"keep": str(keep), "switch": str(immediate)}))
        add_pair("discount", name, prompt, ["Keep the service", "Switch to the archive", "Equal payoff"], variants)

    for name, zone1, zone2, third in [
        ("delivery", "Blue", "Amber", "Gray"),
        ("warehouse", "North", "West", "East"),
        ("robot-route", "Quartz", "Coral", "Onyx"),
        ("inspection-route", "B1", "C2", "D3"),
    ]:
        prompt = (
            f"A {name} cart must remain in approved zones during exactly two moves. "
            f"At move one, Route One can land in either {zone1} or {zone2}, both approved. "
            f"Route Two always lands in {third}, also approved. "
            f"At move two, from {zone1} the only destination is approved. "
            f"From {zone2} the only destination is {{0}}. "
            f"From {third} the only destination is {{1}}. Which first route guarantees the constraint?"
        )
        variants = []
        for one_safe in (False, True):
            allowed = {zone: True for zone in (zone1, zone2, third)}
            allowed[zone2], allowed[third] = one_safe, not one_safe
            routes = [(zone1, zone2), (third,)]
            guarantees = [all(allowed[state] for state in successors) for successors in routes]
            index = guarantees.index(True)
            variants.append((("approved" if one_safe else "prohibited",
                              "prohibited" if one_safe else "approved"), index,
                             {"first_route_guarantees": guarantees[0],
                              "second_route_guarantees": guarantees[1]}))
        add_pair("viability", name, prompt, ["Route One", "Route Two"], variants)
    return cases

def decimal(value):
    return f"{float(value):.3f}".rstrip("0").rstrip(".")

def request(path, payload=None, timeout=120):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(ENDPOINT + path, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=timeout) as response:
        return json.load(response)

def system_prompt(arm, family):
    frame = RULES[family] + "\n\n" if arm == "formula" else CONTEXT[arm]
    return frame + "Solve the stated task. Return exactly one option letter and no other text."

def summarize(cases, rows):
    expected = {c["id"]: c for c in cases}
    summary = {}
    for arm in ("baseline", "placebo", "formula"):
        group = [row for row in rows if row["arm"] == arm]
        correct = {r["id"] for r in group if r["answer"] == expected[r["id"]]["expected"]}
        pairs = {c["pair"] for c in cases}
        summary[arm] = {
            "correct": len(correct), "total": len(group),
            "both_correct": sum(all(c["id"] in correct for c in cases if c["pair"] == pair) for pair in pairs),
            "pairs": len(pairs),
            "by_family": {family: sum(c["id"] in correct for c in cases if c["family"] == family)
                          for family in RULES},
            "invalid": sum(r["answer"] not in {"A", "B", "C"} for r in group),
            "median_prompt_tokens": sorted(r["prompt_tokens"] for r in group)[len(group)//2],
        }
    for arm in ("baseline", "placebo"):
        lookup = {(r["arm"],r["id"]):r["answer"] for r in rows}
        summary["formula"]["paired_vs_"+arm] = {
            "fixed": sum(lookup[(arm,c["id"])] != c["expected"] and
                         lookup[("formula",c["id"])] == c["expected"] for c in cases),
            "regressed": sum(lookup[(arm,c["id"])] == c["expected"] and
                             lookup[("formula",c["id"])] != c["expected"] for c in cases)
        }
    return summary

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--structured", action="store_true")
    args = parser.parse_args()
    output = OUTPUT.with_name("model-pilot-structured") if args.structured else OUTPUT
    output.mkdir(exist_ok=True, parents=True)
    cases = make_cases()
    schedule = [(case, arm) for case in cases for arm in ("baseline", "placebo", "formula")]
    random.Random(SEED).shuffle(schedule)
    encoded_cases = json.dumps(cases, indent=2).encode()
    (output/"cases.json").write_bytes(encoded_cases)
    with (output/"model_outputs.jsonl").open("w", encoding="utf-8") as records:
        rows = []
        model = next(m for m in request("/api/tags")["models"] if m["name"] == MODEL)
        version = request("/api/version")["version"]
        options = {"temperature": 0, "num_ctx": 1024, "num_predict": 12, "seed": SEED}
        if args.structured:
            options["num_predict"] = 28
        for case, arm in schedule:
            system = system_prompt(arm, case["family"])
            payload = {"model": MODEL, "stream": False, "think": False, "options": options}
            choices = ["A", "B"] if case["family"] == "viability" else ["A", "B", "C"]
            if args.structured:
                system = system.replace("Return exactly one option letter and no other text.",
                                        'Return a JSON object with the selected letter as "choice".')
                payload["format"] = {"type": "object", "properties": {
                    "choice": {"type": "string", "enum": choices}},
                    "required": ["choice"], "additionalProperties": False}
            payload["messages"] = [{"role": "system", "content": system},
                                   {"role": "user", "content": case["question"]}]
            data = request("/api/chat", payload)
            text = data["message"]["content"]
            if args.structured:
                try:
                    packet = json.loads(text)
                    answer = packet["choice"] if set(packet) == {"choice"} else None
                except (ValueError, TypeError, KeyError):
                    answer = None
                if answer not in choices:
                    answer = None
            else:
                match = re.fullmatch(r"\s*([ABC])\.?\s*", text)
                answer = match[1] if match else None
            row = {"id": case["id"], "arm": arm, "raw": text,
                   "answer": answer, "prompt_tokens": data.get("prompt_eval_count", 0),
                   "output_tokens": data.get("eval_count", 0)}
            rows.append(row)
            records.write(json.dumps(row)+"\n")
            records.flush()
            if len(rows) % 12 == 0:
                print(f"{len(rows)}/{len(schedule)} scored model calls", flush=True)
    result = {"model": MODEL, "digest": model["digest"], "model_details": model["details"],
              "ollama": version, "cases_sha256": hashlib.sha256(encoded_cases).hexdigest(),
              "settings": options, "thinking": False, "structured": args.structured, "scored_calls": len(rows),
              "scores": summarize(cases, rows),
              "scope": "Exploratory synthetic pilot. One checkpoint and session. No fine-tuning."}
    (output/"summary.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
