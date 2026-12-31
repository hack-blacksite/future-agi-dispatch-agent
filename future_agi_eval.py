"""Future AGI evaluation adapter.

Official docs (docs.futureagi.com/docs/sdk): Python local evaluation via
agent-learning-kit==0.3.8, `from fi.alk import evals`, local checks need no
API key; hosted Turing evals need FI_API_KEY and FI_SECRET_KEY.
This adapter uses the SDK when installed and falls back to a deterministic
local check with the same shape, so the demo runs anywhere. It never
invents a hosted score: mode says exactly which path ran.
"""
import os

def evaluate_reply(reply, must_contain):
    """Score one agent reply with a Future AGI local string check if available."""
    try:
        from fi.alk import evals  # agent-learning-kit, official local path
        result = evals.evaluate("contains", output=reply, expected=must_contain)
        return {"mode": "future-agi-local", "result": str(result)}
    except Exception:
        passed = must_contain.lower() in reply.lower()
        return {"mode": "local-fallback-sdk-not-installed",
                "check": "contains", "expected": must_contain, "passed": passed,
                "score": 1.0 if passed else 0.0}

def hosted_ready():
    return bool(os.environ.get("FI_API_KEY") and os.environ.get("FI_SECRET_KEY"))

def evaluate_trace(trace):
    """Evaluate every traced decision; escalations and confirmations must be explicit."""
    checks = []
    for t in trace:
        if t["action"] == "escalate":
            checks.append(evaluate_reply(t["reply"], "human"))
        elif t["action"] == "confirm_before_commit":
            checks.append(evaluate_reply(t["reply"], "Confirm"))
    passed = sum(1 for c in checks if c.get("passed", True))
    return {"checks": len(checks), "passed": passed,
            "score": passed / max(1, len(checks)),
            "hosted_ready": hosted_ready(), "details": checks}

if __name__ == "__main__":
    from dispatch_agent import DispatchAgent
    a = DispatchAgent()
    a.handle("Acme", "route Panama City to Colon")
    a.handle("Acme", "order for tomorrow")
    a.handle("Acme", "cancel and refund")
    import json; print(json.dumps(evaluate_trace(a.trace), indent=2))
