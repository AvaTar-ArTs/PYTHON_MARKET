# 🔌 MCP SERVER STARTER KIT

**9 Pre-Configured MCP Servers • Auto-Loading Scripts • Resource Optimization • Security Hardening**

---

## 📦 What You Get

A complete, plug-and-play MCP (Model Context Protocol) server configuration suite for AI coding assistants. **Get your AI tools connected to GitHub, filesystem, search, databases, and more in under 5 minutes.**

No more manual configuration. No more broken integrations. No more security gaps.

---

## 🎯 Who This Is For

- **AI Tool Users** using Cursor, Claude Code, Qwen, Gemini CLI, OpenCode
- **DevOps Engineers** setting up AI development environments
- **Teams** standardizing MCP configurations across developers
- **Consultants** deploying AI tooling for clients
- **Anyone** who wants their AI assistant to access real tools and data

---

## 🖥️ 9 Pre-Configured MCP Servers

| Server | What It Does | Use Cases |
|--------|-------------|-----------|
| **Context7** | AI-powered documentation lookup | Find API docs, library references instantly |
| **GitHub** | Repository access and operations | Read code, create issues, manage PRs |
| **Filesystem** | Local file operations | Read, write, search files on your machine |
| **Brave Search** | Web search capability | Research, fact-checking, finding info |
| **Sequential Thinking** | Step-by-step reasoning | Complex problem solving, planning |
| **Notion** | Notion workspace integration | Read/write notes, databases, pages |
| **Memory** | Persistent AI memory | Remember context across sessions |
| **OpenAI** | OpenAI API integration | GPT models, embeddings, moderation |
| **Linear** | Project management | Create issues, track tasks, manage sprints |

---

## ⚡ Key Features

### Auto-Loading Environment Integration
Each server auto-loads API keys from your `.env.d/` system. **No hardcoding secrets. No manual config updates.**

```bash
# Example: GitHub server auto-loads from .env.d/github.env
source ~/.env.d/loader.sh
export GITHUB_TOKEN=$GITHUB_TOKEN_AVATARARTS
```

### Resource Optimization
Built-in resource management prevents AI tools from consuming all your RAM:

```json
{
  "memory_limits": {
    "max_concurrent_servers": 5,
    "per_server_memory_mb": 512,
    "health_check_interval_seconds": 30
  },
  "caching": {
    "enabled": true,
    "ttl_seconds": 300,
    "max_cache_size_mb": 256
  },
  "rate_limiting": {
    "requests_per_minute": 60,
    "burst_limit": 10
  }
}
```

### Security Hardening
- **MCP Allowlist Policy** — Control which servers can run
- **API Key Validation** — Verify keys before use
- **Sandboxed Execution** — Limited file system access
- **Audit Logging** — Track all server operations

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ (for most MCP servers)
- Python 3.10+ (for some servers)
- API keys for the services you want to use

### Installation (5 minutes)

```bash
# 1. Clone or download this kit
cd mcp-server-starter-kit

# 2. Run the setup script
./scripts/setup.sh

# 3. Add your API keys to .env.d/
cp .env.example .env
# Edit .env with your API keys

# 4. Start your AI tool
# The servers will auto-load on next AI tool session
```

### Verify Installation

```bash
# Check server status
./scripts/check-servers.sh

# Test individual servers
./scripts/test-server.sh github
./scripts/test-server.sh filesystem
```

---

## 📁 Directory Structure

```
mcp-server-starter-kit/
├── README.md                    # This file
├── SALES_PAGE.md                # Product sales copy
├── INSTALLATION_GUIDE.md        # Detailed setup instructions
│
├── configs/                     # Server configurations
│   ├── servers.json             # All 9 server definitions
│   ├── allowlist.json           # Security allowlist
│   ├── resource-optimization.json  # Memory & rate limiting
│   ├── .env.example             # API key template
│   └── [service-specific configs]
│
├── servers/                     # Server implementations
│   ├── context7/                # Documentation server
│   ├── github/                  # GitHub integration
│   ├── filesystem/              # File operations
│   ├── brave-search/            # Web search
│   ├── sequential-thinking/     # Reasoning engine
│   ├── notion/                  # Notion integration
│   ├── memory/                  # Persistent memory
│   ├── openai/                  # OpenAI API
│   └── linear/                  # Project management
│
├── scripts/                     # Utility scripts
│   ├── setup.sh                 # Installation script
│   ├── check-servers.sh         # Health check
│   ├── test-server.sh           # Test individual servers
│   ├── rotate-keys.sh           # API key rotation
│   └── backup-configs.sh        # Backup configurations
│
├── docs/                        # Documentation
│   ├── SERVER_REFERENCE.md      # All servers documented
│   ├── SECURITY_GUIDE.md        # Security best practices
│   ├── TROUBLESHOOTING.md       # Common issues and fixes
│   └── ADVANCED_CONFIG.md       # Advanced customization
│
└── examples/                    # Example usage
    ├── github-examples.md       # GitHub server examples
    ├── search-examples.md       # Search examples
    └── workflow-examples.md     # Complete workflows
```

---

## 🔧 Configuration Examples

### GitHub Server
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

### Filesystem Server
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/steven/Projects"],
      "env": {
        "ALLOWED_PATHS": "/Users/steven/Projects,/Users/steven/Documents"
      }
    }
  }
}
```

### Brave Search Server
```json
{
  "mcpServers": {
    "brave-search": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-brave-search"],
      "env": {
        "BRAVE_API_KEY": "${BRAVE_API_KEY}"
      }
    }
  }
}
```

---

## 💡 Use Cases

### For Developers
- **Code Search**: Find code across all your repos instantly
- **Documentation**: Look up any API without leaving your editor
- **GitHub Management**: Create issues, review PRs, manage projects via AI
- **File Operations**: Search, read, and edit files through your AI assistant

### For Teams
- **Standardized Setup**: Everyone uses the same MCP configuration
- **Security Policies**: Centralized allowlist and rate limiting
- **Knowledge Base**: Connect AI to your team's Notion, Linear, GitHub
- **Onboarding**: New devs get working AI tools in 5 minutes

### For Consultants
- **Client Deployments**: Reproducible AI tooling setup
- **Security Auditing**: Built-in security hardening
- **Documentation**: Complete setup guides for clients
- **Support**: Troubleshooting guides included

---

## 🔐 Security Features

### Allowlist Policy
```json
{
  "allowedServers": [
    "github",
    "filesystem",
    "context7",
    "brave-search"
  ],
  "deniedServers": [
    "external-untrusted-server"
  ],
  "requireApproval": [
    "notion",
    "linear"
  ]
}
```

### API Key Management
- Keys loaded from `.env.d/` (not hardcoded)
- Key validation before server startup
- Automatic key rotation support
- Audit logging of all key usage

### Resource Limits
- Memory limits per server
- Rate limiting on API calls
- Health checks every 30 seconds
- Automatic server restart on failure

---

## 📊 What's Included

| Component | Details |
|-----------|---------|
| **Server Configs** | 9 pre-configured MCP servers |
| **Auto-Loading Scripts** | Shell scripts for env.d integration |
| **Resource Optimization** | Memory, caching, rate limiting configs |
| **Security Hardening** | Allowlist, key validation, audit logging |
| **Setup Scripts** | One-command installation |
| **Health Checks** | Server status monitoring |
| **Documentation** | Complete guides and troubleshooting |
| **Examples** | Real-world usage examples |
| **Updates** | Free updates as new servers are added |

---

## 💰 Pricing

### Full Starter Kit
**$49** (one-time purchase, lifetime access)

### What You Get
- All 9 server configurations
- Auto-loading scripts
- Resource optimization configs
- Security hardening
- Complete documentation
- Free updates

---

## 🔒 30-Day Money-Back Guarantee

If this kit doesn't save you time setting up MCP servers, get a full refund. No questions asked.

---

## ❓ FAQ

### Q: Which AI tools does this work with?
**A**: Cursor, Claude Code, Qwen Code, Gemini CLI, OpenCode, and any other tool that supports the MCP protocol.

### Q: Do I need all 9 servers?
**A**: No! Pick the ones you need. GitHub and Filesystem are the most popular starting points.

### Q: Is this secure?
**A**: Yes. API keys are never hardcoded. The allowlist policy controls which servers can run. Resource limits prevent abuse.

### Q: Can I customize the configurations?
**A**: Absolutely. All configs are JSON files you can edit. The setup script creates a copy so originals are preserved.

### Q: What if a server breaks after an update?
**A**: The health check script will detect it. The troubleshooting guide covers common issues. Free updates include fixes.

### Q: Do I need Node.js?
**A**: Most servers use `npx` which requires Node.js 18+. Some servers use Python. The setup script checks prerequisites.

---

## 🚀 Get Instant Access

**Click "I want this" to get the complete MCP Server Starter Kit with all 9 servers, auto-loading scripts, security hardening, and documentation.**

Stop manually configuring MCP servers. Start using them in 5 minutes.
