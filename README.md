# B2B Dispatch Agent — Future AGI Hacks

Team HACK-BLACKSITE. Track: best agent for a real job / real business problems.

## Problem
B2B dispatch desks need an agent that takes orders fast without making
expensive mistakes: committing a vehicle before the client confirms, or
handling cancellations and refunds without a human.

## What the agent does
- Remembers each client route at runtime (per-client memory, no hardcoding).
- Confirms pickup window before committing capacity.
- Escalates sensitive requests (cancel, refund, discount, damage) and
  anything it is unsure about to a human dispatcher.
- Asks for route or day instead of guessing when information is missing.
- Traces every decision for evaluation.

## Future AGI integration
Per official docs (https://docs.futureagi.com/docs/sdk): Python local
evaluation uses `agent-learning-kit==0.3.8` (`from fi.alk import evals`),
local checks need no API key, hosted Turing evaluations need `FI_API_KEY`
and `FI_SECRET_KEY`. `future_agi_eval.py` uses the SDK when installed and
reports its mode honestly; without the SDK it runs a deterministic local
check with the same shape. No hosted score is ever invented.

## Run
```bash
python3 dispatch_agent.py        # live demo conversation + eval score
python3 future_agi_eval.py       # evaluate traced decisions
python3 tests/test_dispatch.py   # test suite
pip install -r requirements.txt  # optional: Future AGI local evaluation SDK
```

## Demo
See DEMO-SCRIPT.md (2-3 minutes).

## Safety rules
Confirm before commit. Escalate when unsure. Trace everything.
Zero commits without confirmation, verified by tests.
