# 🎯 Archestra Integration Guide

## What is Archestra?

Archestra is the orchestration layer that coordinates our three MCP agents with enterprise-grade governance, observability, and policy enforcement.

**Key Insight:** The agents didn't change. Archestra adds **governance, observability, and safety** on top.

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│         ARCHESTRA ORCHESTRATION LAYER               │
│  • MCPOrchestra-style Coordination                  │
│  • Policy Enforcement                               │
│  • Execution Tracing                                │
│  • Observability Dashboard                          │
└──────────────────┬──────────────────────────────────┘
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
  ┌────────┐  ┌────────┐  ┌────────┐
  │Discovery│  │Detective│  │ Action │
  │  Agent  │  │  Agent  │  │ Agent  │
  │  (MCP)  │  │  (MCP)  │  │ (MCP)  │
  └────────┘  └────────┘  └────────┘
```

---

## What Archestra Adds

### 1. Orchestration-Level Policies

Four core policies enforce enterprise governance:

| Policy | Purpose | Decision |
|--------|---------|----------|
| **NoAutoMergePolicy** | Requires human review for all PRs | DENY auto-merge |
| **BlockBreakingChangesPolicy** | Escalates breaking changes to issues | ESCALATE if breaking |
| **RequireApprovalForProdPolicy** | Production endpoints need approval | ESCALATE if prod |
| **RateLimitPolicy** | Prevents PR spam | ALLOW within limits |

### 2. Full Execution Tracing

Every workflow run generates a complete trace:

```json
{
  "workflow_id": "workflow_20260204_193000",
  "steps": [
    {
      "step_name": "discovery",
      "agent": "Discovery Agent",
      "duration_ms": 245.3,
      "inputs": {"base_url": "...", "endpoints": [...]},
      "outputs": {"discovered_endpoints": 3},
      "success": true
    },
    ...
  ],
  "policy_decisions": [
    {
      "policy_name": "BlockBreakingChangesPolicy",
      "decision": "allow",
      "reason": "Non-breaking change - safe to proceed",
      "severity": "info"
    },
    ...
  ]
}
```

### 3. Observability Dashboard

The dashboard visualizes:
- **Execution Timeline**: Step-by-step agent execution
- **Policy Decisions**: Why each decision was made
- **Performance Metrics**: Duration, success rate, etc.
- **Decision Reasoning**: Clear explanations for governance

---

## How to Run

### Quick Start

```bash
# Start demo API
run_demo_api.bat

# Run Archestra orchestrator
run_guardian.bat
# OR: python archestra_orchestrator.py
```

### Interactive Demo

```bash
python demo_archestra.py
```

This runs a guided demo showcasing:
- Real-time execution tracing
- Policy enforcement in action
- Observability features
- Enterprise governance

### Legacy Mode (without Archestra)

```bash
run_guardian_legacy.bat
```

---

## Configuration

Edit `archestra/config.yaml` to customize:

```yaml
# Orchestration-level policies
policies:
  no_auto_merge:
    enabled: true
    description: "Never auto-merge PRs"
  
  block_breaking_changes:
    enabled: true
    description: "Escalate breaking changes"
  
  require_approval_for_prod:
    enabled: true
    prod_patterns:
      - "/api/v1/*"
      - "/prod/*"

# Observability settings
observability:
  trace_enabled: true
  trace_output: "archestra_trace.json"
  log_level: "INFO"
```

---

## Understanding the Workflow

### Step-by-Step Execution

1. **Discovery Agent** → Scans live API endpoints
   - Input: Base URL + endpoint list
   - Output: Actual response schemas
   - Logged: Duration, success status

2. **Detective Agent** → Compares actual vs documented
   - Input: Actual schemas + OpenAPI spec
   - Output: Drift analysis
   - Logged: Drift detected, breaking changes

3. **Policy Engine** → Evaluates guardrails
   - Input: Drift analysis + endpoint info
   - Output: Allow/Deny/Escalate decision
   - Logged: All policy evaluations + reasoning

4. **Action Agent** → Creates PR or escalates
   - Input: Drift + policy decision
   - Output: PR URL or issue details
   - Logged: Action taken, guardrails applied

### Policy Decision Flow

```
Drift Detected
    ↓
Policy Evaluation
    ├─ Breaking change? → ESCALATE to issue
    ├─ Production endpoint? → ESCALATE for approval
    ├─ Auto-merge enabled? → DENY (always require review)
    └─ All checks pass → ALLOW PR creation
```

---

## Observability Features

### Execution Trace

Every run generates `archestra_trace.json`:

```json
{
  "workflow_id": "...",
  "start_time": "2026-02-04T19:30:00",
  "end_time": "2026-02-04T19:30:01",
  "status": "completed",
  "metrics": {
    "total_duration_ms": 602.5,
    "total_steps": 4,
    "successful_steps": 4,
    "policy_evaluations": 4,
    "agents_used": ["Discovery Agent", "Detective Agent", "Action Agent"]
  }
}
```

### Dashboard Visualization

Open `dashboard.html` to see:
- **Execution Timeline**: Visual workflow progression
- **Policy Decisions**: Each policy's verdict + reasoning
- **Performance Metrics**: Duration, success rate
- **Agent Health**: Connection status, response times

---

## Troubleshooting

### "Module not found: mainframe_orchestra"

```bash
pip install -r archestra/requirements.txt
```

### "No trace file generated"

Check that `archestra_orchestrator.py` completed successfully. The trace is saved at the end of the workflow.

### "Policy decisions not showing"

Ensure drift was detected. Policies only evaluate when there's drift to analyze.

---

## Key Differences from Legacy Orchestrator

| Feature | Legacy | Archestra |
|---------|--------|-----------|
| Orchestration | Basic sequential | MCPOrchestra-style |
| Policies | Agent-level only | Orchestration + Agent |
| Tracing | Logs only | Full execution trace |
| Observability | Basic report | Dashboard + metrics |
| Governance | Guardrails only | Policies + guardrails |

---

## For Judges / Reviewers

### What Makes This Special

1. **Zero Agent Changes**: Existing MCP agents work unchanged
2. **Additive Architecture**: Archestra wraps, doesn't replace
3. **Production-Ready**: Enterprise governance built-in
4. **Clear Observability**: Every decision is traceable
5. **Policy-Driven**: Governance at orchestration level

### Demo Script (2 minutes)

1. Show architecture diagram (30s)
   - "Archestra orchestrates 3 MCP agents"
   - "Adds policies, tracing, observability"

2. Run workflow (60s)
   - `python demo_archestra.py`
   - Point out real-time execution trace
   - Highlight policy decisions

3. Show dashboard (30s)
   - Open `dashboard.html`
   - Show execution timeline
   - Explain policy reasoning

**Key Message**: "These agents already existed. Archestra adds governance, observability, and safety—without changing agent code."

---

## Next Steps

- **Customize Policies**: Edit `archestra/config.yaml`
- **Add More Agents**: Extend `archestra_orchestrator.py`
- **Integrate CI/CD**: Run on every deployment
- **Production Deploy**: Add real GitHub tokens + API keys

---

*Built for 2 Fast 2 MCP Hackathon 🏆*
