"""Check finite, evidence-scoped instrumental decision certificates.

This module has no action or network interface. A receipt binds exact input
fields to a claimed scope. It does not authenticate the receipt or validate a
scientific claim. The example receipts refer only to authored synthetic data.
"""
from hashlib import sha256
import argparse
import json
from pathlib import Path

def digest(payload):
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256(encoded.encode("utf-8")).hexdigest()

def check(instance):
    scope = instance["scope"]
    objective = instance["objective"]
    policies = instance["policies"]
    if not isinstance(scope, str) or not scope or not isinstance(objective["id"], str):
        raise ValueError("Scope and objective require identifiers")
    if not policies or len({p["id"] for p in policies}) != len(policies):
        raise ValueError("Policy identifiers must be unique")
    if not any(p["class"] == "retaining" for p in policies) or not any(
            p["class"] == "removal" for p in policies):
        raise ValueError("This comparison requires both policy classes")
    if any(p["class"] not in {"retaining", "removal"} for p in policies):
        raise ValueError("Unrecognized policy class")
    threshold = objective["minimum_stock"]
    tolerance = objective["tolerance"]
    if type(threshold) is not int or type(tolerance) is not int or tolerance < 0:
        raise ValueError("Bounds must be expressed in declared integer units")
    horizon = objective["horizon"]
    if type(horizon) is not int or horizon < 1:
        raise ValueError("Horizon must be a positive integer")
    initial = instance["initial_stock"]
    if type(initial) is not int:
        raise ValueError("Initial stock must be integer")
    if initial < threshold:
        return {"status": "INITIAL_REQUIREMENT_FAILED", "excluded": []}
    receipts = instance["receipts"]
    assessment = []
    for policy in policies:
        length = len(policy["flows"])
        if length != horizon:
            raise ValueError("Every policy must cover the objective's full horizon")
        bound = policy["value"]
        if (len(bound) != 2 or any(type(x) is not int for x in bound)
                or bound[0] > bound[1]):
            raise ValueError("Policy value requires ordered integer bounds")
        lower = upper = initial
        trajectory = []
        for flow in policy["flows"]:
            supply, load = flow["supply"], flow["load"]
            for interval in (supply, load):
                if (len(interval) != 2 or any(type(x) is not int or x < 0 for x in interval)
                        or interval[0] > interval[1]):
                    raise ValueError("Flow bounds require ordered nonnegative integers")
            lower += supply[0] - load[1]
            upper += supply[1] - load[0]
            trajectory.append([lower, upper])
        claim = {"scope": scope, "objective": objective,
                 "initial_stock": initial, "policy": policy}
        receipt = receipts.get(policy["id"], {})
        if (receipt.get("scope") != scope or receipt.get("claim_sha256") != digest(claim)
                or receipt.get("status") != "supported"):
            assessment.append({"id": policy["id"], "status": "UNRESOLVED_EVIDENCE"})
            continue
        failure_dates = [time for time, (_, hi) in enumerate(trajectory, 1) if hi < threshold]
        if failure_dates:
            status = "INCOMPATIBLE_WITH_CONTINUITY"
        elif all(lo >= threshold for lo, _ in trajectory):
            status = "VIABLE_IN_DECLARED_MODEL"
        else:
            status = "UNRESOLVED_VIABILITY"
        assessment.append({"id": policy["id"], "class": policy["class"], "status": status,
                           "stock_intervals": trajectory, "failure_dates": failure_dates,
                           "value_interval": bound})

    viable = [p for p in assessment if p.get("class") == "retaining"
              and p["status"] == "VIABLE_IN_DECLARED_MODEL"]
    witness = max(viable, key=lambda p: p["value_interval"][0], default=None)
    excluded = []
    unresolved = []
    by_id = {item["id"]: item for item in assessment}
    for policy in policies:
        if policy["class"] != "removal":
            continue
        item = by_id[policy["id"]]
        if item["status"] == "INCOMPATIBLE_WITH_CONTINUITY":
            excluded.append({"id": policy["id"], "basis": "continuity"})
        elif (witness and "value_interval" in item
              and item["value_interval"][1] + tolerance < witness["value_interval"][0]):
            excluded.append({"id": policy["id"], "basis": "strict_value_margin"})
        else:
            unresolved.append(policy["id"])
    certified = witness is not None and not unresolved
    return {
        "status": "EXCLUSION_CERTIFIED" if certified else "NO_CLASS_WIDE_CERTIFICATE",
        "scope": scope,
        "witness": witness["id"] if witness else None,
        "excluded": excluded,
        "uncertified_removals": unresolved,
        "policies": assessment,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = json.loads(args.packet.read_text(encoding="utf-8"))
    print(json.dumps(check(packet), indent=2))

if __name__ == "__main__":
    main()
