"""Offline rehearsal only. No clients, file writes, patch application or publication."""
from dataclasses import dataclass

from studio_budget import (Quote, day_at, now_paris, number, reconcile, require,
                           reserve_pair, totals)

STAGES = (("design", "claude"), ("patch", "openai"), ("review", "claude"))


@dataclass(frozen=True)
class Fixture:
    quote: Quote
    result: str
    # Synthetic final cost per attempt (including failures) in micro-EUR.
    costs: tuple


def rehearse(store, run_id, brief, fixtures, tests, clock=now_paris):
    """Use a disposable test ledger. Never interpret model text as executable code."""
    require(type(brief) is str and 0 < len(brief.strip()) <= 1200)
    fixtures = dict(fixtures)
    require(set(fixtures) == {stage for stage, _ in STAGES})
    plan = []
    for stage, provider in STAGES:
        item = fixtures[stage]
        require(type(item) is Fixture and type(item.quote) is Quote)
        require(item.quote.provider == provider)
        require(type(item.result) is str and 0 < len(item.result.strip()) <= 6000)
        plan.append(item.quote)
    day = day_at(clock)
    held = reserve_pair(store, run_id, plan, clock)
    trace = []
    costs = dict.fromkeys(held, 0)

    def simulate(stage, context):
        item = fixtures[stage]
        q = item.quote
        require(day_at(clock) == day)
        _, state = store.read()
        totals(state["entries"], day)
        for provider, amount in held.items():
            row = state["entries"][run_id + ":" + provider]
            require(row["day"] == day and row["maximum"] == amount and row["actual"] is None)
        require(type(item.costs) is tuple and 0 < len(item.costs) <= q.attempts)
        for cost in item.costs:
            require(number(cost) <= q.maximum(day) // q.attempts)
            costs[q.provider] += cost
        trace.append((stage, q.provider, q.model, len(item.costs), tuple(context)))
        return item.result

    design = simulate("design", {"brief": brief})
    patch = simulate("patch", {"brief": brief, "design": design})
    require(patch.startswith("--- a/index.html\n+++ b/index.html\n@@ "))
    passed = tests(patch)
    require(type(passed) is bool)
    trace.append(("qa", passed))
    review = simulate("review", {"brief": brief, "patch": patch, "qa": passed})
    require(review in ("approve", "reject"))
    for provider in held:
        reconcile(store, run_id + ":" + provider,
                  lambda key, row: costs[row["provider"]], clock)
    return dict(status="director_review" if passed and review == "approve" else "revise",
                simulated=True, reserved=held, simulated_cost=costs, trace=trace)
