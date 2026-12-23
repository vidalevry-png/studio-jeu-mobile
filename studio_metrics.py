"""Standard text estimates only. No provider call and no spending authorization."""
import json
import os
import time
from contextlib import contextmanager
from datetime import datetime
from uuid import uuid4
from zoneinfo import ZoneInfo

# USD per million (uncached input, cache read, output), 2026-12-23.
# https://developers.openai.com/api/docs/models/gpt-5.6-terra
# https://developers.openai.com/api/docs/models/gpt-5.6-sol
# https://platform.claude.com/docs/en/about-claude/pricing
from decimal import Decimal as D

RATES = {
    "gpt-5.6-terra": (2, D("0.20"), 12),
    "gpt-5.6-sol": (5, D("0.50"), 30),
    "claude-sonnet-4-6": (3, D("0.30"), 15),
}
PARIS = ZoneInfo("Europe/Paris")


def estimate(model, fresh, cached, output, eur_per_usd):
    if model not in RATES or any(type(n) is not int or n < 0 for n in (fresh, cached, output)):
        return None
    if not isinstance(eur_per_usd, D) or not eur_per_usd.is_finite() or eur_per_usd <= 0:
        return None
    a, b, c = RATES[model]
    return (fresh*a + cached*b + output*c) * eur_per_usd / 1000000


def get(obj, name):
    return obj.get(name) if isinstance(obj, dict) else getattr(obj, name, None)


def measure(provider, response):
    u = get(response, "usage")
    inp = get(u, "input_tokens")
    out = get(u, "output_tokens")
    if provider == "openai":
        cached = get(get(u, "input_tokens_details"), "cached_tokens")
        fresh = inp - cached if type(inp) is int and type(cached) is int else None
        written = None
    elif provider == "claude":
        fresh = inp
        cached = get(u, "cache_read_input_tokens")
        written = get(u, "cache_creation_input_tokens")
    else:
        raise ValueError(provider)
    return dict(model_returned=get(response, "model"), input_fresh=fresh,
                cache_read=cached, cache_write=written, output_total=out,
                reasoning_included=get(get(u, "output_tokens_details"), "reasoning_tokens"),
                finish=get(response, "stop_reason") or get(response, "status"))


@contextmanager
def attempt(provider, role, kwargs, emit=None):
    """Emit one joined measurement per attempt, even on failure. Never log payloads."""
    start = time.monotonic()
    run = os.getenv("GITHUB_RUN_ID", "local")
    retry = os.getenv("GITHUB_RUN_ATTEMPT", "1")
    images = sum(get(block, "type") == "input_image"
                 for msg in kwargs.get("input", []) if isinstance(msg, dict)
                 for block in (msg.get("content") or []) if isinstance(block, dict))
    row = dict(run=run, run_attempt=retry, call=uuid4().hex,
               day=datetime.now(PARIS).date().isoformat(),
               mode=os.getenv("STUDIO_MODE", "dev"), provider=provider, role=role,
               model_requested=kwargs["model"], images=images,
               tools_enabled=bool(kwargs.get("tools")),
               max_output=kwargs.get("max_output_tokens", kwargs.get("max_tokens")),
               verified_eur=None, error=None)
    try:
        yield lambda response: row.update(measure(provider, response))
    except BaseException as exc:
        row["error"] = type(exc).__name__
        raise
    finally:
        row["ms"] = round((time.monotonic()-start)*1000)
        # Comparison scenario only: 1.20 EUR per USD incl. planning buffer.
        value = estimate(row.get("model_returned"), row.get("input_fresh"),
                         row.get("cache_read"), row.get("output_total"), D("1.20"))
        if (images or row["tools_enabled"] or row["error"] or
                provider == "claude" and row.get("cache_write") != 0):
            value = None
        row["scenario_eur"] = str(value) if value is not None else None
        if emit is None:
            print("SURGE_USAGE failed" if row["error"] else "SURGE_USAGE completed")
        else:
            emit("SURGE_USAGE " + json.dumps(row, sort_keys=True))


if __name__ == "__main__":
    for model in RATES:
        for i, o in [(10000, 2000), (25000, 5000), (50000, 10000), (51029, 44131)]:
            print(model, i, o, estimate(model, i, 0, o, D("1.20")))
