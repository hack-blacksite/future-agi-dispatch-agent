# B2B Dispatch Agent

Real B2B logistics dispatch agent for Future AGI Hacks. It remembers client routes, confirms before committing, escalates cancellations/refunds/uncertainty to a human, and traces every decision for Future AGI evaluation.

## Setup
```bash
pip install -r requirements.txt
python3 dispatch_agent.py
python3 -m pytest tests -q
```

Tests: 13 checks, 0 failures. Demo: 5 decisions, score 1.0, 0 commits without confirmation.
