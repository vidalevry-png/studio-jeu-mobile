"""Offline estimate only. No credentials, dispatch, automatic retries or fallback."""
from studio_budget import Quote, PROVIDERS, day_at, now_paris, require
from studio_cycle import Fixture, rehearse

PILOT_ID = "v4.bonus.pilot.1"
LIMIT = 500_000  # micro-EUR per provider across the whole pilot
BRIEF = ("SURGE V4. Clarifier le nombre de touches pour FREIN, le stock restant "
         "et le rythme des événements sans ajouter de bonus. Vérifier 2/3/4 touches.")
# Standard uncached text, USD/million. No cache writes, tools or images.
# https://platform.claude.com/docs/en/about-claude/pricing
# https://developers.openai.com/api/docs/models/gpt-5.6-terra
RATES_DAY = "2026-12-23"
RATES = {"claude": ("claude-sonnet-4-6", 3, 15),
         "openai": ("gpt-5.6-terra", 2, 12)}
# Input and output token assumptions, including reasoning within the output limit.
STEPS = (("design", "claude", 8000, 1500),
         ("patch", "openai", 18000, 6000),
         ("review", "claude", 12000, 1500))


BONUS_STEPS = (("design", "claude", 2700, 1000),
               ("patch", "openai", 4300, 1850),
               ("review", "claude", 3900, 780))


def estimate_plan(day, eur_per_usd_ppm, tax_bps, steps=STEPS):
    require(day == RATES_DAY)
    plan = {}
    held = dict.fromkeys(PROVIDERS, 0)
    for stage, provider, inputs, outputs in steps:
        model, fresh, generated = RATES[provider]
        # Add 15% to each stage before conversion, rounding up in micro-USD.
        margin = ((inputs*fresh + outputs*generated)*15 + 99)//100
        quote = Quote(provider, model, inputs*fresh, outputs*generated, 0, 0, margin,
                      1, eur_per_usd_ppm, tax_bps, RATES_DAY)
        held[provider] += quote.maximum(day)
        require(held[provider] <= LIMIT)
        plan[stage] = quote
    return plan, held


def simulate_pilot(store, eur_per_usd_ppm, tax_bps, clock=now_paris):
    day = day_at(clock)
    plan, _ = estimate_plan(day, eur_per_usd_ppm, tax_bps)
    # Deterministic fixtures only. Charge the worst case in each simulation.
    patch = "--- a/index.html\n+++ b/index.html\n@@ -1 +1 @@\n-FREIN\n+FREIN x1\n"
    outputs = {"design": "Afficher le stock", "patch": patch, "review": "approve"}
    fixtures = {stage: Fixture(q, outputs[stage], (q.maximum(day),))
                for stage, q in plan.items()}
    return rehearse(store, PILOT_ID, BRIEF, fixtures,
                    lambda diff: "+FREIN x1" in diff, clock)
