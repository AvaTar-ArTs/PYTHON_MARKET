# Installation Guide

**Fabric Prompt Engineering Toolkit**

---

## Option 1: Standalone Use (Recommended for Beginners)

No installation required! Just copy and paste.

### Steps:
1. **Browse the patterns**: Open the `patterns/` folder
2. **Find what you need**: Use `PATTERN_REFERENCE.md` to find the right pattern
3. **Open a pattern**: Each pattern is in its own folder (e.g., `patterns/extract_wisdom/`)
4. **Copy the system prompt**: Open `system.md` and copy all content
5. **Paste into your AI tool**: 
   - **Claude**: Paste in the "System" field or first message
   - **ChatGPT**: Use Custom Instructions or paste as first message
   - **Gemini**: Paste as first message
   - **Cursor**: Use in `.cursor/rules/` or chat
   - **Any AI**: Just paste as your system prompt
6. **Add your content**: Paste your text/question as the user message
7. **Get results**: The AI will follow the pattern structure

### Example: Using `extract_wisdom`
```
1. Open: patterns/05-extraction/extract_wisdom/system.md
2. Copy all content
3. Paste into Claude's system prompt field
4. Paste your article/transcript/podcast as user message
5. Get: Ideas, insights, quotes, habits, and facts extracted
```

---

## Option 2: Fabric CLI Integration (For Power Users)

If you want command-line access and automation.

### Prerequisites
- Python 3.8+
- pip

### Install Fabric
```bash
pip install fabric-ai
```

Or follow the official installation: https://github.com/danielmiessler/fabric

### Copy Patterns to Fabric
```bash
# Copy all patterns to your Fabric configuration
cp -r patterns/* ~/.config/fabric/patterns/

# Copy strategies
cp -r strategies/* ~/.config/fabric/strategies/
```

### Verify Installation
```bash
# List available patterns
fabric --list

# Test a pattern
echo "Your content here" | fabric --pattern summarize
```

### Usage Examples
```bash
# Analyze a file
cat article.md | fabric --pattern extract_wisdom

# Use with a strategy
cat code.py | fabric --pattern review_code --strategy cot

# Save output to file
cat transcript.txt | fabric --pattern summarize > summary.md

# Interactive mode
fabric --pattern create_hormozi_offer --interactive
```

---

## Option 3: Integration with AI Coding Assistants

### Cursor
Add patterns to your project rules:
```bash
# Copy a pattern to your project
cp patterns/coding_master/system.md .cursor/rules/coding-master.md
```

### GitHub Copilot
Use patterns in Copilot Chat:
1. Open Copilot Chat
2. Paste pattern content as context
3. Add your question/code

### Claude Code
Add to your Claude Code configuration:
```bash
# Copy patterns
cp patterns/* ~/.claude/patterns/
```

---

## Option 4: Custom Integration

### As a Library in Your Project
```python
# Load a pattern
def load_pattern(pattern_name):
    with open(f'patterns/{pattern_name}/system.md', 'r') as f:
        return f.read()

# Use with OpenAI API
import openai

pattern = load_pattern('extract_wisdom')
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": pattern},
        {"role": "user", "content": your_content}
    ]
)
```

### As Part of Your Workflow
```bash
# In your .bashrc or .zshrc
alias extract-wisdom='fabric --pattern extract_wisdom'
alias summarize='fabric --pattern summarize'
alias review-code='fabric --pattern review_code'
```

---

## Troubleshooting

### Pattern Not Found
- Check the pattern name spelling
- Use `PATTERN_REFERENCE.md` to find the correct name
- Patterns are organized by category in numbered folders

### Output Not What Expected
- Make sure you copied the ENTIRE `system.md` file
- Try a different AI model (Claude vs. ChatGPT vs. Gemini)
- Add more context in your user message

### Fabric CLI Not Working
- Verify installation: `fabric --version`
- Check Python version: `python3 --version`
- Reinstall: `pip install --upgrade fabric-ai`

---

## Next Steps

1. **Read `QUICK_START.md`** for a 5-minute walkthrough
2. **Browse `PATTERN_REFERENCE.md`** to see all 228 patterns
3. **Try 3 patterns** that match your current work
4. **Bookmark this toolkit** for future reference

---

## Need Help?

- **Documentation**: See other guide files in this package
- **Pattern Reference**: `PATTERN_REFERENCE.md`
- **Quick Start**: `QUICK_START.md`
- **Email Support**: [Your support email]
