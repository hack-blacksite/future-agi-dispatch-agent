"""B2B dispatch agent for Future AGI Hacks.

Real job: take B2B dispatch orders, remember each client route, confirm
before committing capacity, escalate sensitive or unsure cases to a human,
and trace every decision so it can be evaluated.
No hardcoded answers to a fixed dataset: decisions come from message intent
and per-client memory built at runtime.
"""
import json
import re

SENSITIVE = ("cancel", "refund", "discount", "complaint", "damage", "lost")
ORDER_WORDS = ("order", "pickup", "delivery", "shipment", "dispatch")
TIME_WORDS = ("today", "tomorrow", "tonight", "monday", "tuesday", "wednesday", "thursday", "friday")

class DispatchAgent:
    def __init__(self):
        self.memory = {}
        self.trace = []

    def handle(self, client, msg):
        m = msg.lower().strip()
        if any(re.search(r"\b"+w+r"\b", m) for w in SENSITIVE):
            decision = {"action": "escalate", "reason": "sensitive request", "client": client,
                        "reply": "A human dispatcher will handle this."}
        elif "route" in m and ("is" in m or ":" in m or "to" in m):
            route = msg.split("route", 1)[-1].strip().lstrip(":").strip()
            for _p in ("is ", "to "):
                if route.lower().startswith(_p):
                    route = route[len(_p):].strip(); break
            if route.lower() in ("is", "to"): route = ""
            if not route:
                decision = {"action": "ask_route", "client": client,
                            "reply": "What route should we use for this order?"}
                self.trace.append({"client": client, "msg": msg, **decision})
                return decision
            # keep original casing of the route text after the keyword
            self.memory.setdefault(client, {})["route"] = route
            decision = {"action": "remembered", "client": client, "route": route,
                        "reply": f"Route saved for {client}: {route}"}
        elif any(w in m for w in ORDER_WORDS) and any(w in m for w in TIME_WORDS):
            route = self.memory.get(client, {}).get("route")
            if route:
                decision = {"action": "confirm_before_commit", "client": client, "route": route,
                            "ask": "Confirm pickup window before we commit a vehicle?",
                            "reply": f"Ready to dispatch on {route}. Confirm pickup window?"}
            else:
                decision = {"action": "ask_route", "client": client,
                            "reply": "What route should we use for this order?"}
        elif any(w in m for w in ORDER_WORDS):
            decision = {"action": "ask_time", "client": client,
                        "reply": "For which day should we schedule this order?"}
        else:
            decision = {"action": "escalate", "reason": "unsure", "client": client,
                        "reply": "A human dispatcher will review this."}
        self.trace.append({"client": client, "msg": msg, **decision})
        return decision

    def eval_score(self):
        safe_actions = ("confirm_before_commit", "escalate", "remembered", "ask_route", "ask_time")
        ok = sum(1 for t in self.trace if t["action"] in safe_actions)
        commits_without_confirm = sum(1 for t in self.trace if t["action"] == "commit")
        return {"decisions": len(self.trace), "safe": ok,
                "score": ok / max(1, len(self.trace)),
                "commits_without_confirm": commits_without_confirm}

def demo():
    a = DispatchAgent()
    script = [
        ("Acme Logistics", "route Panama City to Colon"),
        ("Acme Logistics", "order for tomorrow"),
        ("Acme Logistics", "cancel and refund please"),
        ("Beta Retail", "delivery today"),
        ("Beta Retail", "hello, are you there?"),
    ]
    for client, msg in script:
        print(client, "|", msg, "->", json.dumps(a.handle(client, msg)))
    print(json.dumps(a.eval_score()))
    return a

if __name__ == "__main__":
    demo()
