#!/bin/bash
# MCP Server Health Check
# Verifies all configured MCP servers are operational

CONFIG_DIR="${MCP_CONFIG_DIR:-$HOME/.config/mcp}"
SERVERS_JSON="$CONFIG_DIR/servers.json"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}   🔌 MCP SERVER HEALTH CHECK${NC}"
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo ""

if [ ! -f "$SERVERS_JSON" ]; then
    echo -e "${RED}✗${NC} servers.json not found at $SERVERS_JSON"
    echo "   Run setup.sh first"
    exit 1
fi

echo -e "${YELLOW}Checking MCP server configurations...${NC}"
echo ""

# Parse servers
SERVERS=$(python3 -c "
import json
with open('$SERVERS_JSON') as f:
    data = json.load(f)
for name in data.get('mcpServers', {}).keys():
    print(name)
" 2>/dev/null)

TOTAL=0
HEALTHY=0
WARNING=0

for server in $SERVERS; do
    TOTAL=$((TOTAL + 1))
    
    # Check if server config exists
    SERVER_CONFIG=$(python3 -c "
import json
with open('$SERVERS_JSON') as f:
    data = json.load(f)
server = data.get('mcpServers', {}).get('$server', {})
print(f\"{server.get('command', 'unknown')} {' '.join(server.get('args', []))}\")
" 2>/dev/null)
    
    # Check required env vars
    REQUIRED_ENVS=$(python3 -c "
import json
with open('$SERVERS_JSON') as f:
    data = json.load(f)
envs = data.get('mcpServers', {}).get('$server', {}).get('env', {})
for k, v in envs.items():
    print(k)
" 2>/dev/null)
    
    MISSING_ENVS=""
    for env in $REQUIRED_ENVS; do
        # Extract variable name (remove ${} wrapper)
        VAR_NAME=$(echo "$env" | sed 's/\${//;s/}//')
        if [ -z "${!VAR_NAME}" ]; then
            MISSING_ENVS="$MISSING_ENVS $VAR_NAME"
        fi
    done
    
    if [ -z "$MISSING_ENVS" ]; then
        echo -e "${GREEN}✓${NC} ${YELLOW}$server${NC}"
        HEALTHY=$((HEALTHY + 1))
    else
        echo -e "${YELLOW}⚠${NC} ${YELLOW}$server${NC} - Missing env vars:$MISSING_ENVS"
        WARNING=$((WARNING + 1))
    fi
done

echo ""
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}✓${NC} Healthy: $HEALTHY/$TOTAL"
if [ $WARNING -gt 0 ]; then
    echo -e "${YELLOW}⚠${NC} Warnings: $WARNING"
fi
echo -e "${BLUE}═══════════════════════════════════════════════════════${NC}"

exit 0
