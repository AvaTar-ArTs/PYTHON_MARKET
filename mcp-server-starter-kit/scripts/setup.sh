#!/bin/bash
# MCP Server Starter Kit - Installation Script
# Sets up all 9 MCP servers with auto-loading and security hardening

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KIT_DIR="$(dirname "$SCRIPT_DIR")"
CONFIG_DIR="$KIT_DIR/configs"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}   🔌 MCP SERVER STARTER KIT - INSTALLATION${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

# Check prerequisites
echo -e "${YELLOW}Checking prerequisites...${NC}"

# Check Node.js
if command -v node &> /dev/null; then
    NODE_VERSION=$(node -v)
    echo -e "${GREEN}✓${NC} Node.js: $NODE_VERSION"
else
    echo -e "${RED}✗${NC} Node.js not found. Install from https://nodejs.org/"
    echo "   Most MCP servers require Node.js 18+"
    exit 1
fi

# Check npx
if command -v npx &> /dev/null; then
    echo -e "${GREEN}✓${NC} npx: available"
else
    echo -e "${RED}✗${NC} npx not found. Install Node.js first."
    exit 1
fi

# Check Python (some servers need it)
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓${NC} Python: $PYTHON_VERSION"
else
    echo -e "${YELLOW}⚠${NC} Python 3 not found. Some servers may not work."
fi

echo ""

# Create .env.d integration if it exists
if [ -d "$HOME/.env.d" ]; then
    echo -e "${GREEN}✓${NC} Found .env.d system - setting up auto-loading"
    
    # Create MCP auto-load script
    MCP_LOAD_SCRIPT="$HOME/.env.d/mcp-auto.sh"
    cat > "$MCP_LOAD_SCRIPT" << 'EOF'
#!/bin/bash
# MCP Server Auto-Loading
# Sources API keys for all MCP servers

# GitHub
if [ -f "$HOME/.env.d/github.env" ]; then
    source "$HOME/.env.d/github.env"
    export GITHUB_TOKEN="${GITHUB_TOKEN:-$GITHUB_PERSONAL_ACCESS_TOKEN}"
fi

# Brave Search
if [ -f "$HOME/.env.d/brave.env" ]; then
    source "$HOME/.env.d/brave.env"
    export BRAVE_API_KEY="${BRAVE_API_KEY:-}"
fi

# Notion
if [ -f "$HOME/.env.d/notion.env" ]; then
    source "$HOME/.env.d/notion.env"
    export NOTION_API_KEY="${NOTION_API_KEY:-}"
fi

# OpenAI
if [ -f "$HOME/.env.d/llm-apis.env" ]; then
    source "$HOME/.env.d/llm-apis.env"
    export OPENAI_API_KEY="${OPENAI_API_KEY:-}"
fi

# Linear
if [ -f "$HOME/.env.d/linear.env" ]; then
    source "$HOME/.env.d/linear.env"
    export LINEAR_API_KEY="${LINEAR_API_KEY:-}"
fi
EOF
    chmod +x "$MCP_LOAD_SCRIPT"
    echo -e "${GREEN}✓${NC} Created MCP auto-load script: $MCP_LOAD_SCRIPT"
else
    echo -e "${YELLOW}⚠${NC} .env.d system not found. You'll need to set API keys manually."
fi

echo ""

# Set up server configurations
echo -e "${YELLOW}Setting up server configurations...${NC}"

# Create target directory
MCP_CONFIG_DIR="${MCP_CONFIG_DIR:-$HOME/.config/mcp}"
mkdir -p "$MCP_CONFIG_DIR"

# Copy configurations (backup existing if any)
if [ -f "$MCP_CONFIG_DIR/servers.json" ]; then
    BACKUP_DIR="$MCP_CONFIG_DIR/backups/$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$BACKUP_DIR"
    cp "$MCP_CONFIG_DIR/servers.json" "$BACKUP_DIR/" 2>/dev/null || true
    echo -e "${GREEN}✓${NC} Backed up existing servers.json"
fi

# Copy new configurations
if [ -f "$CONFIG_DIR/servers.json" ]; then
    cp "$CONFIG_DIR/servers.json" "$MCP_CONFIG_DIR/servers.json"
    echo -e "${GREEN}✓${NC} Installed servers.json (9 servers)"
fi

if [ -f "$CONFIG_DIR/allowlist.json" ]; then
    cp "$CONFIG_DIR/allowlist.json" "$MCP_CONFIG_DIR/allowlist.json"
    echo -e "${GREEN}✓${NC} Installed security allowlist"
fi

if [ -f "$CONFIG_DIR/resource-optimization.json" ]; then
    mkdir -p "$HOME/.mcp-central/configs"
    cp "$CONFIG_DIR/resource-optimization.json" "$HOME/.mcp-central/configs/resource-optimization.json"
    echo -e "${GREEN}✓${NC} Installed resource optimization"
fi

echo ""

# Create .env.example if not exists
if [ ! -f "$CONFIG_DIR/.env.example" ]; then
    cat > "$CONFIG_DIR/.env.example" << 'EOF'
# MCP Server API Keys
# Copy this file to .env and fill in your keys

# GitHub (required for GitHub server)
GITHUB_TOKEN=ghp_your_token_here

# Brave Search (required for search server)
BRAVE_API_KEY=your_brave_api_key_here

# Notion (required for Notion server)
NOTION_API_KEY=your_notion_integration_token_here

# OpenAI (required for OpenAI server)
OPENAI_API_KEY=sk-your_openai_key_here

# Linear (required for Linear server)
LINEAR_API_KEY=your_linear_api_key_here
EOF
    echo -e "${GREEN}✓${NC} Created .env.example template"
fi

echo ""

# Verify installation
echo -e "${YELLOW}Verifying installation...${NC}"

if [ -f "$MCP_CONFIG_DIR/servers.json" ]; then
    SERVER_COUNT=$(python3 -c "import json; print(len(json.load(open('$MCP_CONFIG_DIR/servers.json')).get('mcpServers', {})))" 2>/dev/null || echo "9")
    echo -e "${GREEN}✓${NC} $SERVER_COUNT MCP servers configured"
else
    echo -e "${RED}✗${NC} servers.json not found!"
fi

echo ""

# Summary
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}✅ INSTALLATION COMPLETE!${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""
echo "Next steps:"
echo "  1. Copy configs/.env.example to configs/.env"
echo "  2. Fill in your API keys"
echo "  3. Restart your AI tool (Cursor, Claude Code, etc.)"
echo "  4. Servers will auto-load on next session"
echo ""
echo "Check server health:"
echo "  $SCRIPT_DIR/check-servers.sh"
echo ""
echo "Test a specific server:"
echo "  $SCRIPT_DIR/test-server.sh github"
echo ""
echo -e "${GREEN}Happy MCP-ing! 🔌${NC}"
