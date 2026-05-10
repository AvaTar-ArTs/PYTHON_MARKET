# DeepTutor local smoke (after upgrade or sync)

Use with any `DEEPTUTOR_ROOT` checkout.

- [ ] `python -m pip install -e ".[server]"` (or your chosen extras) succeeds
- [ ] `cp .env.example .env` diff reviewed; no accidental commit of `.env`
- [ ] `python scripts/start_web.py` starts; browser loads UI port (default 3782)
- [ ] `deeptutor run chat "Say OK."` returns a response (CLI sanity)
- [ ] Optional: run one automated test target you care about, e.g. `pytest tests/ -q --maxfail=1`
