# API Chaos Guardian 🛡️

**Automated API Drift Detection & Remediation System** powered by Multi-Agent Orchestration.

> 🏆 Built for the 2 Fast 2 MCP Hackathon  
> 🎯 **Archestra-Powered** orchestration with enterprise governance  
> 🤖 Three specialized MCP agents working in harmony  
> 🛡️ Guardrails-first approach to safe automation  
> 📊 Full execution tracing and observability

---

## 🎯 The Problem

APIs evolve faster than documentation. Developers add fields, change types, or remove endpoints—but forget to update the OpenAPI spec. This causes:

- ❌ **Broken integrations** when clients rely on outdated docs
- ❌ **Wasted developer time** manually syncing docs
- ❌ **Lost trust** from API consumers

**API Chaos Guardian** solves this with intelligent automation.

---

## 📊 Architecture

### High-Level Overview (with Archestra)
```
┌─────────────────────────────────────────────────────────────┐
│              ARCHESTRA ORCHESTRATION LAYER                   │
│  • MCPOrchestra-style Coordination                           │
│  • Policy Enforcement (4 core policies)                      │
│  • Execution Tracing & Observability                         │
│  • Enterprise Governance                                     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │   USER TRIGGER        │
         │  "Check API drift"    │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  AGENT 1: Discovery   │
         │  Scans live APIs      │
         │  Returns actual schema│
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  AGENT 2: Detective   │
         │  Compares docs vs     │
         │  reality              │
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  AGENT 3: Action      │
         │  (with Guardrails)    │
         │  - Creates PR         │
         │  - OR blocks if unsafe│
         └───────────┬───────────┘
                     │
                     ▼
         ┌───────────────────────┐
         │  OUTPUTS              │
         │  • GitHub PR          │
         │  • Audit logs         │
         │  • Workflow report    │
         └───────────────────────┘
```

### The Three Agents

#### 🔍 Agent 1: Discovery
**MCP Server:** `agents/discovery/server.py`

**Tools:**
- `discover_api_endpoints(base_url, endpoints)` - Scans live API and extracts actual response schemas
- `scan_github_repo(repo_url, branch)` - Clones repo and finds route definitions via regex

**Output:** JSON with actual API schemas

---

#### 🕵️ Agent 2: Detective
**MCP Server:** `agents/detective/server.py`

**Tools:**
- `analyze_drift(actual_schema, openapi_file, endpoint)` - Compares actual vs documented schemas

**Features:**
- OpenAPI YAML parsing
- Schema diff detection (added/removed/changed fields)
- LLM-powered breaking change analysis (Claude)
- Rule-based fallback when no API key

**Output:** Drift analysis with severity and recommendations

---

#### ⚡ Agent 3: Action
**MCP Server:** `agents/action/server.py`

**Tools:**
- `create_pr_for_drift(drift_analysis, repo_name)` - Creates GitHub PR or escalates

**Guardrails:**
- ✅ **Auto-fix allowed:** Adding new fields (non-breaking)
- ❌ **Escalate required:** Removing fields, type changes, high severity

**Output:** PR URL or issue details

---

## 🎯 Archestra Orchestration Features

### What Archestra Adds

API Chaos Guardian uses **Archestra orchestration** to provide enterprise-grade governance:

#### 1. **Orchestration-Level Policies**
- **NoAutoMergePolicy**: All PRs require human review
- **BlockBreakingChangesPolicy**: Breaking changes escalated to issues
- **RequireApprovalForProdPolicy**: Production endpoints need approval
- **RateLimitPolicy**: Prevents PR spam

#### 2. **Full Execution Tracing**
Every workflow run generates a complete trace with:
- Step-by-step execution timeline
- Input/output for each agent
- Duration metrics
- Policy decision reasoning

#### 3. **Observability Dashboard**
Real-time visualization of:
- Agent execution flow
- Policy evaluations
- Performance metrics
- Decision audit trail

#### 4. **Enterprise Governance**
- Centralized policy management
- Audit logs for compliance
- Clear decision reasoning
- Production-ready safety

> **Key Insight**: The MCP agents didn't change. Archestra adds **governance, observability, and safety** on top.

See [ARCHESTRA_GUIDE.md](ARCHESTRA_GUIDE.md) for detailed documentation.

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.9+
- Node.js 16+ (for demo API)
- Git

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd api-chaos-guardian
```

### 2. Install Python Dependencies
```bash
# For all agents
pip install -r agents/discovery/requirements.txt
pip install -r agents/detective/requirements.txt
pip install -r agents/action/requirements.txt
```

### 3. Install Node Dependencies (Demo API)
```bash
cd demo-app
npm install
```

### 4. Set Environment Variables (Optional)
```bash
# For LLM analysis (Agent 2)
export ANTHROPIC_API_KEY="your-key-here"

# For GitHub PR creation (Agent 3)
export GITHUB_TOKEN="your-token-here"
```

> **Note:** The system works without these keys! It will use rule-based analysis and simulate PRs.

---

## 🎮 Running the Demo

### Step 1: Start the Demo API
```bash
cd demo-app
node server.js
```

The API will run at `http://localhost:3000` with intentional drift:
- `/users` endpoint has a `phone` field NOT documented in `openapi.yaml`

### Step 2: Run the Orchestrator
```bash
cd ..
python archestra_orchestrator.py

# OR use the convenience script:
run_guardian.bat

# For interactive demo:
python demo_archestra.py

# Legacy (without Archestra):
run_guardian_legacy.bat
```

### Expected Output:
```
🚀 Starting API Chaos Guardian Workflow
============================================================

📡 STEP 1: API Discovery
Scanning endpoints at http://localhost:3000
✅ Discovered 3 endpoints

🔍 STEP 2: Drift Detection
Analyzing /users...
🚨 DRIFT DETECTED: /users
✅ No drift: /posts
✅ No drift: /comments

⚡ STEP 3: Taking Action (1 drifts found)
Processing /users...
✅ PR simulated (no GitHub token)

============================================================
📊 WORKFLOW COMPLETE - SUMMARY
============================================================
Endpoints scanned: 3
Drifts detected: 1
PRs created: 1
Issues created: 0

📄 Full report saved to: workflow_report.json
```

---

## 📁 Project Structure

```
api-chaos-guardian/
├── agents/
│   ├── discovery/
│   │   ├── server.py          # MCP server for API scanning
│   │   └── requirements.txt
│   ├── detective/
│   │   ├── server.py          # MCP server for drift analysis
│   │   └── requirements.txt
│   └── action/
│       ├── server.py          # MCP server for PR creation
│       └── requirements.txt
├── demo-app/
│   ├── server.js              # Express.js test API
│   ├── openapi.yaml           # Intentionally outdated docs
│   └── package.json
├── tests/
│   ├── test_discovery.py
│   ├── test_detective.py
│   └── test_route_parsing.py
├── orchestrator.py            # Main workflow coordinator
├── workflow_report.json       # Generated after run
├── README.md
└── QUICKSTART.md              # Quick start guide
```

---

## 🛡️ Guardrails in Action

The system enforces safety rules:

| Change Type | Auto-Fix? | Reason |
|-------------|-----------|--------|
| ✅ Add new field | YES | Backward-compatible |
| ❌ Remove field | NO | Breaking change |
| ❌ Change type | NO | Breaking change |
| ❌ High severity | NO | Requires review |

When guardrails block an action, the system creates a GitHub issue instead of a PR.

---

## 🎯 Use Cases

1. **CI/CD Integration** - Run on every deployment to catch drift
2. **Scheduled Audits** - Daily cron job to check all APIs
3. **Pre-Merge Checks** - GitHub Action to validate PRs
4. **Developer Tool** - Local CLI for quick checks

---

## 🔮 Future Enhancements

- [ ] Support for FastAPI, Django REST Framework
- [ ] Slack/Discord notifications
- [ ] Web dashboard for drift history
- [ ] Multi-repo scanning
- [ ] Custom guardrail rules via config
- [ ] GraphQL schema support

---

## 📜 License

MIT License - See LICENSE file

---

## 🙏 Acknowledgments

Built with:
- [MCP (Model Context Protocol)](https://modelcontextprotocol.io/)
- [Anthropic Claude](https://www.anthropic.com/)
- [PyGithub](https://github.com/PyGithub/PyGithub)

---

## 📞 Contact

Questions? Open an issue or reach out!

**Built for Archestra AI Hackathon 2025** 🚀
#   a p i - c h a o s - g u a r d i a n  
 