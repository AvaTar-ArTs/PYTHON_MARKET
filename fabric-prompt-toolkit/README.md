# 🧵 Fabric Prompt Engineering Toolkit

**228 Production-Tested AI Prompt Patterns + 9 Reasoning Strategies**

---

## Quick Start

### Option 1: Standalone Use (No Installation Required)
1. Browse the `patterns/` directory
2. Open any pattern folder (e.g., `patterns/extract_wisdom/`)
3. Copy the contents of `system.md`
4. Paste as system prompt in your AI tool (Claude, ChatGPT, Gemini, etc.)
5. Paste your content as the user message
6. Get expert-level output

### Option 2: With Fabric CLI
```bash
# Install Fabric (if not already installed)
# Follow instructions at https://github.com/danielmiessler/fabric

# Copy patterns to your Fabric directory
cp -r patterns/* ~/.config/fabric/patterns/

# Use a pattern
cat your-content.md | fabric --pattern extract_wisdom
```

---

## Directory Structure

```
fabric-prompt-toolkit/
├── README.md                    # This file
├── SALES_PAGE.md                # Product sales copy
├── INSTALLATION_GUIDE.md        # Detailed setup instructions
├── QUICK_START.md               # 5-minute getting started
├── PATTERN_REFERENCE.md         # Complete pattern catalog
│
├── patterns/                    # 228 prompt patterns
│   ├── 01-coding-development/   # 24 patterns
│   ├── 02-cybersecurity/        # 22 patterns
│   ├── 03-analysis/             # 27 patterns
│   ├── 04-content-creation/     # 20 patterns
│   ├── 05-extraction/           # 35 patterns
│   ├── 06-summarization/        # 14 patterns
│   ├── 07-business-strategy/    # 10 patterns
│   ├── 08-visualization/        # 9 patterns
│   ├── 09-education/            # 11 patterns
│   ├── 10-writing-improvement/  # 8 patterns
│   ├── 11-philosophy/           # 12 patterns
│   ├── 12-self-improvement/     # 16 patterns
│   ├── 13-rating-evaluation/    # 7 patterns
│   ├── 14-translation/          # 3 patterns
│   └── 15-utility/              # 13 patterns
│
├── strategies/                  # 9 reasoning strategies
│   ├── standard.json
│   ├── cot.json                 # Chain-of-Thought
│   ├── tot.json                 # Tree-of-Thought
│   ├── self-consistent.json
│   ├── reflexion.json
│   ├── aot.json                 # Atom-of-Thought
│   ├── ltm.json                 # Least-to-Most
│   ├── self-refine.json
│   └── cod.json                 # Chain-of-Draft
│
└── bonus/
    ├── prompt_engineering_guide.md
    ├── official_pattern_template.md
    └── pattern_explanations.md
```

---

## Pattern Format

Every pattern follows this structure:

```markdown
# IDENTITY
Who the AI should be (e.g., "You are an expert cybersecurity analyst...")

# GOALS (optional)
What the exercise aims to accomplish

# STEPS
Detailed, sequential instructions for the AI to follow

# OUTPUT SECTIONS
Structure of the expected output

# OUTPUT INSTRUCTIONS
Formatting constraints (Markdown, bullet counts, word limits, etc.)

# INPUT
Placeholder for user-provided content
```

---

## Popular Patterns to Start With

| Pattern | Category | Use For |
|---------|----------|---------|
| `extract_wisdom` | Extraction | Get insights from any content |
| `create_hormozi_offer` | Business | Create irresistible offers |
| `analyze_prose` | Analysis | Rate writing quality |
| `humanize` | Writing | Make AI text sound human |
| `coding_master` | Development | Explain coding concepts |
| `rate_value` | Rating | Evaluate content value |
| `find_logical_fallacies` | Analysis | Identify argument flaws |
| `write_hackerone_report` | Security | Bug bounty reports |
| `summarize` | Summarization | Quick content summaries |
| `create_prd` | Development | Product requirements docs |

---

## Tips for Best Results

1. **Choose the right pattern** — Browse `PATTERN_REFERENCE.md` for descriptions
2. **Use with the right AI** — Claude excels at analysis, ChatGPT at creativity
3. **Provide clear input** — Better input = better output
4. **Experiment with strategies** — Try `cot` (Chain-of-Thought) for complex tasks
5. **Combine patterns** — Use `extract_wisdom` then `summarize` for deep insights

---

## Support

- **Documentation**: See `INSTALLATION_GUIDE.md` and `QUICK_START.md`
- **Pattern Reference**: See `PATTERN_REFERENCE.md` for all 228 patterns
- **Email**: [Your support email]

---

**Enjoy your prompt engineering toolkit! 🎉**
