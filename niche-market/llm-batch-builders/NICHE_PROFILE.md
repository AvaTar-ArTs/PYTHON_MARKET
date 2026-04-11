# Niche: LLM batch automation (non-chat)

## One-line pitch

**Builders automating prompts** pay for **file → API → JSONL** because chat UIs don’t scale and notebooks aren’t deployable.

## Buyer persona

- **Role:** Indie hacker, automation engineer, technical marketer.
- **Budget band:** $49–$299 for tooling; higher for custom integrations.
- **Where they search:** “batch openai prompts”, “run prompts from file python”, GitHub issues.

## Search / intent clusters

- batch chatgpt api from file
- openai prompts txt python script
- jsonl llm results log

## Supply gap

| Typical bad result | Your offer |
|--------------------|------------|
| Colab cells | **CLI**: dry-run + JSONL append |
| Generic “AI dev” gigs | **Scoped**: prompts file in, logged rows out |

## Proof to ship

- [ ] `--dry-run` demo in video.
- [ ] One real call blurred (no key on screen).

## Linked products in this repo

- `GAP_PRODUCTS/llm_prompt_batch/` (`run_prompts.py`, `sample_prompts.txt`)
- `01_AI_LLM_TOOLS/llm_orchestration`, `multi_llm_systems`

## Risks / compliance

- Buyer supplies API key; document **no key storage**. Rate limits and costs are the buyer’s responsibility.
