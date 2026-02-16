# 🎯 API Chaos Guardian - Quick Reference

## 🚀 How to Run (Simple)

### Option 1: Using Scripts (Easiest)
```bash
# Terminal 1 (if API not running):
run_demo_api.bat

# Terminal 2:
run_guardian.bat
```

### Option 2: Manual
```bash
# Terminal 1 (if API not running):
cd demo-app
node server.js

# Terminal 2:
python orchestrator.py
```

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `orchestrator.py` | Main entry point - runs all 3 agents |
| `run_guardian.bat` | Quick run script |
| `HOW_TO_RUN.md` | Detailed instructions |
| `workflow_report.json` | Generated output with full details |
| `demo-app/server.js` | Test API with intentional drift |
| `demo-app/openapi.yaml` | Outdated documentation |

---

## 🤖 The Three Agents

### Agent 1: Discovery (`agents/discovery/server.py`)
- Scans live API endpoints
- Extracts actual response schemas
- Can also scan GitHub repos

### Agent 2: Detective (`agents/detective/server.py`)
- Compares actual vs documented schemas
- Detects drift (added/removed/changed fields)
- Uses LLM to analyze breaking changes

### Agent 3: Action (`agents/action/server.py`)
- Creates GitHub PRs for safe changes
- Escalates breaking changes to issues
- Enforces guardrail rules

---

## 🛡️ Guardrails

| Change | Auto-Fix? | Why? |
|--------|-----------|------|
| ✅ Add field | YES | Non-breaking |
| ❌ Remove field | NO | Breaking |
| ❌ Change type | NO | Breaking |
| ❌ High severity | NO | Needs review |

---

## 📊 Expected Output

```
🚀 Starting API Chaos Guardian Workflow
============================================================

📡 STEP 1: API Discovery
✅ Discovered 3 endpoints

🔍 STEP 2: Drift Detection
🚨 DRIFT DETECTED: /users

⚡ STEP 3: Taking Action
✅ PR simulated (no GitHub token)

============================================================
📊 WORKFLOW COMPLETE - SUMMARY
============================================================
Endpoints scanned: 3
Drifts detected: 1
PRs created: 1
```

---

## 🔧 Configuration

Edit `orchestrator.py` line 119-124:
```python
config = {
    "base_url": "http://localhost:3000",  # Your API
    "endpoints": ["/users", "/posts"],     # Endpoints to check
    "openapi_file": "path/to/openapi.yaml",
    "repo_name": "username/repo"           # For GitHub PRs
}
```

---

## 🐛 Common Issues

**"Connection refused"**
→ Start demo API first: `run_demo_api.bat`

**"Module not found"**
→ Install deps: `pip install -r agents/*/requirements.txt`

**"No drift detected"**
→ Check that `demo-app/openapi.yaml` is missing the `phone` field

---

## 🎯 What Makes This Special

1. **Guardrails-First** - Safety is built-in, not bolted-on
2. **Works Offline** - No API keys required (uses fallbacks)
3. **Real Problem** - API drift affects every company
4. **Production-Ready** - Error handling, logging, reports
5. **Extensible** - Easy to add more agents or rules

---

## 📞 Quick Help

- **Full docs:** `README.md`
- **How to run:** `HOW_TO_RUN.md`
- **Project status:** `walkthrough.md`
- **Build plan:** `.gemini/antigravity/brain/.../task.md`

---

## 🏆 Hackathon Highlights

✅ All 3 agents implemented  
✅ End-to-end workflow working  
✅ Guardrails enforced  
✅ Comprehensive documentation  
✅ Live demo ready  

**Status:** Phase 1 Complete (Days 1-7) 🎉

---

*Built for Archestra AI Hackathon 2025*
