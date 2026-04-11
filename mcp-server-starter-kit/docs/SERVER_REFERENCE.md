# 🔌 MCP Server Reference

**Complete documentation for all 9 pre-configured MCP servers**

---

## 1. Context7 - Documentation Server

**Purpose**: Instantly look up API documentation for any library or framework.

**Setup**:
```json
{
  "context7": {
    "command": "npx",
    "args": ["-y", "@upstash/context7-mcp"],
    "env": {}
  }
}
```

**Usage Examples**:
- "Look up the Flask request object documentation"
- "Show me how to use pandas.DataFrame.merge"
- "What are the options for React.useEffect?"

**Best For**: Developers who need quick API reference without leaving their editor.

---

## 2. GitHub - Repository Integration

**Purpose**: Full GitHub integration for code access, issue management, and PR workflows.

**Setup**:
```json
{
  "github": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-github"],
    "env": {
      "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
    }
  }
}
```

**Required**: GitHub Personal Access Token with `repo` scope

**Usage Examples**:
- "Read the README from https://github.com/user/repo"
- "Create an issue for this bug"
- "List open PRs in this repository"
- "Search for files containing 'TODO'"

**Best For**: Managing GitHub workflows without leaving your AI assistant.

---

## 3. Filesystem - Local File Operations

**Purpose**: Allow AI to read, search, and edit files on your local machine.

**Setup**:
```json
{
  "filesystem": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"],
    "env": {
      "ALLOWED_PATHS": "/Users/steven/Projects,/Users/steven/Documents"
    }
  }
}
```

**Security**: Always restrict `ALLOWED_PATHS` to specific directories. Never allow root access.

**Usage Examples**:
- "Read the contents of src/main.py"
- "Search for all files containing 'TODO'"
- "Create a new file at docs/notes.md"

**Best For**: Letting AI work with your local codebase and documents.

---

## 4. Brave Search - Web Search

**Purpose**: Web search capability for research and fact-checking.

**Setup**:
```json
{
  "brave-search": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-brave-search"],
    "env": {
      "BRAVE_API_KEY": "${BRAVE_API_KEY}"
    }
  }
}
```

**Required**: Brave Search API key (free tier: 2,000 queries/month)

**Usage Examples**:
- "Search for the latest Python 3.12 features"
- "Find documentation on the new React hooks"
- "What's the current version of Node.js?"

**Best For**: Research, fact-checking, finding current information.

---

## 5. Sequential Thinking - Reasoning Engine

**Purpose**: Step-by-step reasoning for complex problem solving.

**Setup**:
```json
{
  "sequential-thinking": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
  }
}
```

**No API key required**

**Usage Examples**:
- "Help me plan the architecture for this app"
- "Break down this problem into steps"
- "Think through the security implications"

**Best For**: Complex reasoning, planning, and problem decomposition.

---

## 6. Notion - Workspace Integration

**Purpose**: Connect AI to your Notion workspace for notes, databases, and pages.

**Setup**:
```json
{
  "notion": {
    "command": "npx",
    "args": ["-y", "@notionhq/client"],
    "env": {
      "NOTION_API_KEY": "${NOTION_API_KEY}"
    }
  }
}
```

**Required**: Notion Integration Token

**Usage Examples**:
- "Add a note to my project database"
- "Read the contents of this page"
- "Search my workspace for 'API'"

**Best For**: Teams using Notion as their knowledge base.

---

## 7. Memory - Persistent AI Memory

**Purpose**: Remember context and information across AI sessions.

**Setup**:
```json
{
  "memory": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-memory"]
  }
}
```

**No API key required**

**Usage Examples**:
- "Remember that I'm using Python 3.12"
- "What did we decide about the API design?"
- "Save this code pattern for later"

**Best For**: Maintaining context across sessions and conversations.

---

## 8. OpenAI - API Integration

**Purpose**: Access OpenAI models for embeddings, moderation, and other tasks.

**Setup**:
```json
{
  "openai": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-openai"],
    "env": {
      "OPENAI_API_KEY": "${OPENAI_API_KEY}"
    }
  }
}
```

**Required**: OpenAI API key

**Usage Examples**:
- "Generate embeddings for this text"
- "Moderate this content"
- "Classify this text"

**Best For**: Integrating OpenAI services into your AI workflow.

---

## 9. Linear - Project Management

**Purpose**: Connect AI to Linear for issue tracking and project management.

**Setup**:
```json
{
  "linear": {
    "command": "npx",
    "args": ["-y", "@linearhq/linear-sdk"],
    "env": {
      "LINEAR_API_KEY": "${LINEAR_API_KEY}"
    }
  }
}
```

**Required**: Linear API key

**Usage Examples**:
- "Create an issue for this bug"
- "List my assigned issues"
- "Update the status of issue PROJ-123"

**Best For**: Teams using Linear for project management.

---

## 🔧 Custom Server Configuration

To add a custom MCP server:

1. Create a server configuration in `configs/servers.json`:
```json
{
  "my-custom-server": {
    "command": "npx",
    "args": ["-y", "my-mcp-server"],
    "env": {
      "MY_API_KEY": "${MY_API_KEY}"
    }
  }
}
```

2. Add the env variable to your `.env` file:
```bash
MY_API_KEY=your_key_here
```

3. Restart your AI tool to load the new server.

---

## 📋 Server Compatibility Matrix

| Server | Cursor | Claude Code | Qwen | Gemini CLI | OpenCode |
|--------|--------|-------------|------|------------|----------|
| Context7 | ✅ | ✅ | ✅ | ✅ | ✅ |
| GitHub | ✅ | ✅ | ✅ | ✅ | ✅ |
| Filesystem | ✅ | ✅ | ✅ | ✅ | ✅ |
| Brave Search | ✅ | ✅ | ✅ | ✅ | ✅ |
| Sequential Thinking | ✅ | ✅ | ✅ | ✅ | ✅ |
| Notion | ✅ | ✅ | ✅ | ✅ | ✅ |
| Memory | ✅ | ✅ | ✅ | ✅ | ✅ |
| OpenAI | ✅ | ✅ | ✅ | ✅ | ✅ |
| Linear | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🎯 Recommended Starter Set

**For most developers, start with these 4:**

1. **GitHub** - Code access and issue management
2. **Filesystem** - Local file operations
3. **Context7** - Documentation lookup
4. **Brave Search** - Web search

Add others as needed for your workflow.
