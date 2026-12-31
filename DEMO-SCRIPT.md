# Demo script (2-3 minutes)

0:00 Problem: B2B dispatch desks lose orders when an agent commits a vehicle
without confirming, or answers a cancellation/refund on its own.
0:30 Live run: `python3 dispatch_agent.py`
- Acme route is remembered.
- Tomorrow order: agent asks to confirm pickup window before committing.
- Cancel/refund: escalated to a human, never auto-approved.
- Unknown client with no route: agent asks for the route instead of guessing.
1:30 Evaluation: `python3 future_agi_eval.py`
- Every decision is traced; Future AGI local evaluation checks that
  escalations mention a human and confirmations actually ask to confirm.
- Hosted Turing evals activate with FI_API_KEY/FI_SECRET_KEY; local checks
  need no key (official Future AGI docs).
2:15 Tests: `python3 tests/test_dispatch.py` — show checks passing, zero
commits without confirmation.
2:40 Close: confirm before commit, escalate when unsure, trace everything.
