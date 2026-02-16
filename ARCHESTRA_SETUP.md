# Archestra Platform Setup Guide

## Prerequisites
- Docker Desktop installed and running
- Ports 3000 and 9000 available
- LLM API key (Anthropic, OpenAI, etc.)

## Step 1: Pull and Run Archestra

**Windows PowerShell:**
```powershell
docker pull archestra/platform:latest

docker run -p 9000:9000 -p 3000:3000 `
  -e ARCHESTRA_QUICKSTART=true `
  -v /var/run/docker.sock:/var/run/docker.sock `
  -v archestra-postgres-data:/var/lib/postgresql/data `
  -v archestra-app-data:/app/data `
  archestra/platform
```

**Linux/Mac:**
```bash
docker pull archestra/platform:latest

docker run -p 9000:9000 -p 3000:3000 \
  -e ARCHESTRA_QUICKSTART=true \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v archestra-postgres-data:/var/lib/postgresql/data \
  -v archestra-app-data:/app/data \
  archestra/platform
```

## Step 2: Access Archestra UI
Open: http://localhost:3000

## Step 3: Configure LLM API Key
1. Go to Settings → LLM API Keys
2. Add your Anthropic or OpenAI key

## Step 4: Register Our MCP Agents

### Add Discovery Agent
1. Go to MCP Registry → Add New
2. Select "Add Custom MCP Server"
3. Configure:
   - Name: `api-chaos-guardian-discovery`
   - Command: `python`
   - Args: `C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian\agents\discovery\server.py`

### Add Detective Agent
1. Go to MCP Registry → Add New
2. Configure:
   - Name: `api-chaos-guardian-detective`
   - Command: `python`
   - Args: `C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian\agents\detective\server.py`

### Add Action Agent
1. Go to MCP Registry → Add New
2. Configure:
   - Name: `api-chaos-guardian-action`
   - Command: `python`
   - Args: `C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian\agents\action\server.py`

## Step 5: Create API Chaos Guardian Agent

1. Go to Agents → Create New
2. Name: "API Chaos Guardian"
3. System Prompt:
```
You are an API drift detection and remediation agent. You have access to three tools:
1. Discovery Agent - Scans live APIs for their actual schemas
2. Detective Agent - Compares actual schemas to OpenAPI documentation
3. Action Agent - Creates GitHub PRs to fix drift or escalates breaking changes

Your workflow:
1. First, discover the API endpoints using the Discovery Agent
2. Then, analyze each endpoint for drift using the Detective Agent
3. Finally, create PRs or issues using the Action Agent

Always explain what you're doing at each step.
```

4. Enable all tools from the three MCP servers
5. Save

## Step 6: Create MCP Gateway

1. Go to MCP Gateways → Create New
2. Set "API Chaos Guardian" as sub-agent
3. Save and copy configuration
4. Use the gateway URL and auth token in your orchestrator

## Verification

1. Open Chat UI
2. Select "API Chaos Guardian" agent
3. Ask: "Scan the API at http://localhost:3001 for endpoints /users, /posts, /health"
4. Observe Archestra orchestrating your agents!

## Screenshots to Capture

- [ ] Archestra Dashboard (main view)
- [ ] MCP Registry with 3 agents
- [ ] Agent configuration page
- [ ] Chat UI with agent interaction
- [ ] Execution trace/observability
- [ ] MCP Gateway configuration
