# 🎯 2-Minute Demo Script for Judges

## Setup (Before Demo)
- Demo API running at `http://localhost:3000`
- Terminal ready in project directory
- Dashboard open in browser (optional)

---

## Script (Exactly 2 minutes)

### 0:00 - 0:30 | Introduction & Architecture (30 seconds)

**Show**: README architecture diagram or dashboard

**Say**:
> "API Chaos Guardian detects when APIs drift from their documentation and automatically fixes it. We use **three MCP agents** orchestrated by **Archestra**."
>
> "Discovery scans live APIs, Detective compares them to docs, and Action creates PRs to fix drift. **Archestra adds governance, observability, and safety—without changing any agent code.**"

**Visual**: Point to architecture diagram showing Archestra layer on top of 3 MCP agents

---

### 0:30 - 1:30 | Live Execution (60 seconds)

**Run**: `python demo_archestra.py`

**As it runs, narrate**:

```
[Demo starts]
```

> "Watch the execution trace in real-time..."

```
📡 STEP 1: Discovery Agent
Scanning endpoints at http://localhost:3000
✅ Discovered 3 endpoints
```

> "Discovery found our API endpoints and extracted their actual schemas."

```
🔍 STEP 2: Detective Agent
Analyzing /users...
🚨 DRIFT DETECTED: /users
```

> "Detective compared the live API to the OpenAPI spec and found drift—the API has a 'phone' field that's not documented."

```
🛡️ STEP 3: Policy Engine
Evaluating guardrails...
• BlockBreakingChangesPolicy: ALLOW (non-breaking)
• NoAutoMergePolicy: DENY (requires review)
```

> "**This is where Archestra shines.** Four orchestration-level policies evaluate the change. It's non-breaking, so we can auto-fix, but our NoAutoMerge policy requires human review."

```
⚡ STEP 4: Action Agent
✅ PR simulated (no GitHub token)
```

> "Action creates a PR to update the docs. If this were a breaking change, it would escalate to a GitHub issue instead."

---

### 1:30 - 2:00 | Observability & Wrap-up (30 seconds)

**Show**: Execution trace summary or dashboard

**Say**:
> "Every decision is traceable. We see exactly which policies ran, why they made their decisions, and performance metrics."
>
> "**Key insight**: These agents already existed. Archestra adds **governance, observability, and safety** on top—that's production-ready API governance."

**Final Visual**: Show `archestra_trace.json` or dashboard execution timeline

---

## Key Points to Emphasize

1. **Archestra's Role**: "Orchestration, policies, and observability—without changing agents"
2. **Policy Enforcement**: "Breaking changes escalated, non-breaking changes auto-fixed"
3. **Observability**: "Every decision is traceable and auditable"
4. **Production-Ready**: "Enterprise governance built-in"

---

## Backup Talking Points (if time allows)

- "4 orchestration-level policies enforce enterprise governance"
- "Full execution trace exported to JSON for audit compliance"
- "Dashboard visualizes the entire workflow"
- "Works offline—no API keys required for demo"

---

## What to Show Judges

1. **Architecture diagram** - Shows Archestra layer
2. **Live demo** - `python demo_archestra.py`
3. **Execution trace** - Terminal output or `archestra_trace.json`
4. **Dashboard** - Visual execution timeline (optional)

---

## Timing Breakdown

| Time | Section | Focus |
|------|---------|-------|
| 0:00-0:30 | Intro | Problem + Architecture |
| 0:30-1:30 | Demo | Live execution with narration |
| 1:30-2:00 | Wrap | Observability + Key message |

---

## The One Sentence to Remember

> "These agents already existed. Archestra adds **governance, observability, and safety**—without changing agent code."

This sentence explains:
- ✅ Why Archestra matters
- ✅ Why the design is production-ready
- ✅ Why MCP + Archestra together are powerful

---

## Common Judge Questions & Answers

**Q: "How does Archestra help here?"**
> "Archestra provides orchestration-level policies, full execution tracing, and observability. It's the governance layer that makes this production-ready."

**Q: "What if there's a breaking change?"**
> "Our BlockBreakingChangesPolicy escalates it to a GitHub issue for human review. We never auto-fix breaking changes."

**Q: "Can you show me the execution trace?"**
> [Open `archestra_trace.json` or dashboard] "Every step is logged with inputs, outputs, duration, and policy decisions."

**Q: "Did you modify the MCP agents?"**
> "No! That's the beauty of Archestra. The agents work unchanged. Archestra wraps them with governance and observability."

---

## Success Criteria

After 2 minutes, judges should understand:
- ✅ What the project does (API drift detection + auto-fix)
- ✅ How Archestra is used (orchestration + policies + observability)
- ✅ Why it's production-ready (governance, tracing, safety)
- ✅ The architecture (3 MCP agents + Archestra layer)

---

*Practice this script 2-3 times before the demo to nail the timing!*
