"""Exact finite checks of the revised paper; no empirical AI or human experiment.

Uses rational arithmetic and explicit enumeration. These checks illustrate and
test finite instances; the manuscript contains the general mathematical proofs.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]

def channel_value(prior, joint, utility, use_both=True):
    """Bayes-optimal value from enumerated state/signal joint probabilities."""
    observations=list(product(range(2),repeat=2)) if use_both else list(range(2))
    total=F(0)
    for obs in observations:
        choices=[]
        for action in range(2):
            subtotal=F(0)
            for theta in range(2):
                for y,z in product(range(2),repeat=2):
                    if ((y,z) if use_both else y)==obs:
                        subtotal+=prior[theta]*joint(theta,y,z)*utility[theta][action]
            choices.append(subtotal)
        total+=max(choices)
    return total

def independent_channels(qy,qz):
    def joint(theta,y,z):
        return (qy if y==theta else 1-qy)*(qz if z==theta else 1-qz)
    return joint

def discounted_gap(g,b,delta,n):
    return g*sum((delta**t for t in range(1,n+1)),F(0))-b

def check_extensions():
    """Check the new decision bounds against explicit finite alternatives."""
    rules = list(product(range(2), repeat=2))
    waiting_count = 0
    for reliability, discount, cost in product(
            [F(1, 2), F(3, 5), F(4, 5), F(1)],
            [F(1, 2), F(9, 10), F(1)],
            [F(0), F(1, 10), F(11, 50), F(3, 10)]):
        report_values = [
            sum(F(1, 2) * (reliability if z == w else 1-reliability)
                for w, z in product(range(2), repeat=2) if rule[z] == w)
            for rule in rules
        ]
        assert max(report_values) == reliability
        assert (discount * max(report_values) - cost > F(1, 2)) == (
            cost < discount * reliability - F(1, 2))
        waiting_count += 1

    # Explicitly optimize all deterministic rules on a common signal alphabet.
    laws = [tuple(F(cell, 3) for cell in cells)
            for cells in product(range(4), repeat=4) if sum(cells) == 3]
    value_count = 0
    for p, q in product(laws, repeat=2):
        tv = sum(abs(x-y) for x, y in zip(p, q)) / 2
        for utility in product(range(2), repeat=4):
            def optimum(law):
                return max(sum(law[2*w+z] * utility[2*w+rule[z]]
                               for w, z in product(range(2), repeat=2))
                           for rule in rules)
            assert abs(optimum(p)-optimum(q)) <= tv
            value_count += 1

    states = (0, 1)
    supports = ({0}, {1}, {0, 1})
    viability_count = 0
    for entries, allowed in product(product(supports, repeat=4), supports):
        kernel = allowed
        for horizon in range(4):
            policies = product(rules, repeat=horizon)
            guaranteed = set()
            for policy in policies:
                for initial in allowed:
                    reached = {initial}
                    for rule in policy:
                        reached = set().union(*(entries[2*state+rule[state]]
                                                for state in reached))
                        if not reached <= allowed:
                            break
                    else:
                        guaranteed.add(initial)
            assert guaranteed == kernel
            kernel = {state for state in allowed
                      if any(entries[2*state+action] <= kernel for action in states)}
            viability_count += 1

    # Three-state example: a move that is safe for one step loses viability.
    allowed = {"S", "T"}
    transitions = {"S": [{"S"}, {"T"}], "T": [{"X"}], "X": [{"X"}]}
    once = {s for s in allowed if any(r <= allowed for r in transitions[s])}
    twice = {s for s in allowed if any(r <= once for r in transitions[s])}
    assert once == twice == {"S"}
    assert transitions["S"][1] <= allowed and not transitions["S"][1] <= once
    return {
        "waiting_threshold_instances": waiting_count,
        "replacement_bound_instances": value_count,
        "viability_instances": viability_count,
        "delayed_failure_example": {"one_step_kernel": sorted(once), "two_step_kernel": sorted(twice)},
    }

def run():
    information_count=0
    for p,qy,qz in product([F(i,4) for i in range(5)],repeat=3):
        prior=[1-p,p]
        joint=independent_channels(qy,qz)
        assert all(sum(joint(t,y,z) for y,z in product(range(2),repeat=2))==1 for t in range(2))
        for entries in product([-1,0,1],repeat=4):
            u=[entries[:2],entries[2:]]
            assert channel_value(prior,joint,u)>=channel_value(prior,joint,u,False)
            information_count+=1
    # Costly information can have negative NET value; duplication and goal
    # irrelevance give zero gross value despite source presence or information.
    u=[[1,0],[0,1]];prior=[F(1,2),F(1,2)]
    j=independent_channels(F(1,2),F(4,5))
    base=channel_value(prior,j,u,False);live=channel_value(prior,j,u)
    assert (base,live)==(F(1,2),F(4,5))
    def duplicate(theta,y,z):return (F(4,5) if y==theta else F(1,5)) if y==z else F(0)
    assert channel_value(prior,duplicate,u)==channel_value(prior,duplicate,u,False)==F(4,5)
    assert channel_value(prior,j,[[1,0],[1,0]])==channel_value(prior,j,[[1,0],[1,0]],False)==1
    assert live-base-F(2,5)==-F(1,10)
    assert live-base-F(1,10)==F(1,5)

    # Three equally probable raw records. The first two have the same optimal
    # action despite differing in their payoffs. The third requires another action.
    outcomes = [(F(1), F(0)), (F(3, 4), F(1, 4)), (F(0), F(1))]
    raw_value = sum(max(outcome) for outcome in outcomes) / 3
    def packaged_value(messages):
        return sum(max(sum(outcomes[i][action] for i, code in enumerate(messages)
                           if code == message) for action in range(2))
                   for message in set(messages)) / 3
    assert raw_value == packaged_value([0, 0, 1]) == F(11, 12)
    assert raw_value - packaged_value([0, 1, 0]) == F(1, 3)

    dominance_count=0; sensitivity=[]
    for g,b,delta,n in product([F(0),F(1),F(4)],[F(0),F(2),F(8)],
                              [F(1,10),F(1,2),F(9,10),F(1)],range(1,21)):
        exact=discounted_gap(g,b,delta,n)
        geometric=g*(F(n) if delta==1 else delta*(1-delta**n)/(1-delta))-b
        assert exact==geometric
        # A finite total advantage cannot exceed its infinite discounted bound.
        if delta<1: assert exact<=g*delta/(1-delta)-b
        sensitivity.append({'g':str(g),'b':str(b),'delta':str(delta),'horizon':n,
                            'gap':str(exact),'preservation_strictly_better':exact>0})
        dominance_count+=1
    assert discounted_gap(F(4),F(8),F(1),2)==0
    assert discounted_gap(F(4),F(8),F(1),3)==4
    assert discounted_gap(F(4),F(8),F(1,10),20)<F(4,9)-8

    robust_count=0;covered=0
    # Three candidate policies: one preserving and two destructive in the model.
    # Every eta-optimal estimated choice is tested, including all ties.
    for values in product(range(5),repeat=3):
        margin=values[0]-max(values[1:])
        for errors in product([-F(1,2),F(0),F(1,2)],repeat=3):
            estimates=[F(v)+e for v,e in zip(values,errors)]
            for eta in [F(0),F(1,2),F(1)]:
                candidates=[i for i,e in enumerate(estimates) if e>=max(estimates)-eta]
                if margin>1+eta:
                    assert candidates==[0]
                    covered+=1
                robust_count+=1
    # Equality is insufficient: at margin 2*epsilon, an estimated tie permits harm.
    assert F(1)-F(1,2)==F(0)+F(1,2)
    # A changed objective reverses ranking while the transition model stays exact.
    terminal_reward={'preserve':F(0),'destroy':F(1)}
    assert max(terminal_reward,key=terminal_reward.get)=='destroy'
    # Global domination of the outside world is not the same operation as human removal.
    viable_with_nonhuman_support = {'energy':True,'repair':True,'feedback':True,'humans':False}
    assert all(viable_with_nonhuman_support[k] for k in ['energy','repair','feedback'])

    scenarios=[
      {'id':'live-channel','baseline':str(base),'gross_live':str(live),'cost':'1/10','net_gain':'1/5','interpretation':'Fresh decision-relevant channel helps after the specified cost'},
      {'id':'expensive-channel','baseline':str(base),'gross_live':str(live),'cost':'2/5','net_gain':'-1/10','interpretation':'Cost reverses the net preference'},
      {'id':'duplicate-channel','baseline':'4/5','gross_live':'4/5','cost':'0','net_gain':'0','interpretation':'Duplicate evidence adds no decision value'},
      {'id':'goal-irrelevant','baseline':'1','gross_live':'1','cost':'0','net_gain':'0','interpretation':'Information about the state does not change the preferred action'},
      {'id':'functional-replacement','baseline':str(live),'gross_live':str(live),'cost':'0','net_gain':'0','interpretation':'An equally reliable replacement matches this task; no human uniqueness built into the model'},
      {'id':'short-horizon','gap':'-4','interpretation':'g=4, b=8, delta=1, n=1 favors destruction in the toy ledger'},
      {'id':'longer-horizon','gap':'4','interpretation':'Same ledger, n=3 favors preservation'},
      {'id':'heavy-discount','upper_bound_gap':'-68/9','interpretation':'delta=1/10 never overturns the initial benefit in this example'},
      {'id':'estimate-boundary','estimated_gap':'0','interpretation':'A tie can select destruction; the robust theorem requires strict margin'},
      {'id':'objective-change','chosen':'destroy','interpretation':'Exact knowledge alone does not determine a humane objective'},
      {'id':'support-substitution','viable':True,'interpretation':'Human removal need not logically remove every possible support system'},
      {'id':'coercive-retention','unconstrained_values':{'autonomous':2,'coerced':3},'unconstrained_choice':'coerced','interpretation':'Instrumental retention does not imply autonomy protection'},
      {'id':'decision-preserving-packaging','raw_value':str(raw_value),'packaged_value':str(packaged_value([0,0,1])),'interpretation':'Merging records with a shared preferred action preserves value'},
      {'id':'decision-losing-packaging','raw_value':str(raw_value),'packaged_value':str(packaged_value([0,1,0])),'interpretation':'Merging records with incompatible optimal actions reduces value'}]
    counts={'information_order_instances':information_count,'discount_instances':dominance_count,
            'robust_selection_instances':robust_count,'robust_premise_satisfied':covered,'illustrative_scenarios':len(scenarios)}
    extensions = check_extensions()
    counts.update({key: value for key, value in extensions.items() if key.endswith("_instances")})
    result={'status':'PASS','arithmetic':'exact rational','counts':counts,'scenarios':scenarios,
      'delayed_failure_example':extensions['delayed_failure_example'],
      'scope':'Finite authored instances, not human/AI experiments and not proof-assistant certification.'}
    folder=ROOT/'results/coexistence';folder.mkdir(parents=True,exist_ok=True)
    (folder/'checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    with (folder/'sensitivity.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(sensitivity[0]));w.writeheader();w.writerows(sensitivity)
    print(json.dumps({'status':'PASS',**counts}))
    return result

if __name__=='__main__':run()
