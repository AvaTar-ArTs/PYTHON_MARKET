# Where the real code lives

To **functionally** mimic DeepTutor you need **the full repository tree**, not only docs.

```text
+ DEEPTUTOR_DEFAULT=/Users/steven/PYTHON_MARKETPLACE_MASTER/My-Deep-Proprietary
+ DEEPTUTOR_UPSTREAM_STYLE=/Users/steven/Downloads/Compressed/DeepTutor-main
+ MY_SETUP_MIMIC=/Users/steven/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic
```

| Surface | Path under `DEEPTUTOR_ROOT` |
|---------|-----------------------------|
| Core package | `deeptutor/` |
| CLI | `deeptutor_cli/` |
| Next.js UI | `web/` |
| Ops scripts | `scripts/` |
| Requirements lockfiles | `requirements/*.txt`, `requirements.txt` |
| Tests | `tests/` |

**This mimic folder (`MY_SETUP/deeptutor-mimic`)** holds:

- **Bundled mirrors** of files that rarely diverge from product intent (`AGENTS.md`, `SKILL.md`, `.env.example`, `pyproject.toml`, Docker assets).
- **Your** runbooks and flow descriptions.

When upstream or proprietary changes, refresh bundles:

```bash
source ~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic/scripts/set-root.sh
~/PYTHON_MARKETPLACE_MASTER/MY_SETUP/deeptutor-mimic/scripts/sync-bundled-from-root.sh
```
