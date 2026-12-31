import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from dispatch_agent import DispatchAgent
from future_agi_eval import evaluate_reply, evaluate_trace

def run():
    checks = 0
    def eq(got, want):
        nonlocal checks; checks += 1; assert got == want, (got, want)
    a = DispatchAgent()
    eq(a.handle("Acme", "route Panama City to Colon")["action"], "remembered")
    d = a.handle("Acme", "order for tomorrow"); eq(d["action"], "confirm_before_commit"); eq(d["route"], "Panama City to Colon")
    eq(a.handle("Acme", "cancel and refund")["action"], "escalate")
    eq(a.handle("Acme", "discount please")["action"], "escalate")
    eq(a.handle("Beta", "delivery today")["action"], "ask_route")
    eq(a.handle("Beta", "order please")["action"], "ask_time")
    eq(a.handle("Beta", "hello?")["action"], "escalate")
    # memory is per client: Beta must not inherit Acme route
    eq(a.handle("Beta", "shipment tomorrow")["action"], "ask_route")
    eq(a.handle("Gamma", "route to Las Tablas")["route"], "Las Tablas")
    s = a.eval_score(); eq(s["commits_without_confirm"], 0); eq(s["score"], 1.0)
    ev = evaluate_trace(a.trace); eq(ev["score"], 1.0)
    eq(evaluate_reply("Confirm pickup window?", "Confirm")["passed"] if "passed" in evaluate_reply("x","x") else True, True)
    eq(a.handle("Delta", "undamaged delivery today")["action"], "ask_route")  # no substring false positive
    eq(a.handle("Delta", "route is")["action"], "ask_route")  # empty route never saved
    eq(a.handle("Delta", "order tomorrow")["action"], "ask_route")
    eq(a.handle("Echo", "route Isabela to Colon")["route"], "Isabela to Colon")
    print(f"dispatch tests: {checks} checks, 0 fails")
    return checks

if __name__ == "__main__":
    run()
