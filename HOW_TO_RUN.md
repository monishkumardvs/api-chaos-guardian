# 🚀 How to Run API Chaos Guardian

## Quick Start (3 Steps)

### Step 1: Verify Demo API is Running
The demo API should already be running. Check by opening:
```
http://localhost:3000
```

If not running, open a terminal and run:
```bash
cd "C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian"
run_demo_api.bat
```

Keep this terminal open!

---

### Step 2: Run the Guardian
Open a **NEW** terminal and run:
```bash
cd "C:\Users\22211\OneDrive\Documents\API CHAOS GUARDIAN\api-chaos-guardian"
run_guardian.bat
```

Or manually:
```bash
python orchestrator.py
```

---

### Step 3: Check the Results
After the workflow completes, you'll see:
- ✅ Summary in the terminal
- 📄 `workflow_report.json` with full details

---

## What You'll See

```
🚀 Starting API Chaos Guardian Workflow
============================================================

📡 STEP 1: API Discovery
Scanning endpoints at http://localhost:3000
Scanning http://localhost:3000/users...
Scanning http://localhost:3000/posts...
Scanning http://localhost:3000/comments...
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
🎉 API Chaos Guardian workflow complete!
```

---

## Understanding the Output

### Drift Detected on `/users`
The demo API returns:
```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com",
  "phone": "123-456-7890"  ← This field is NOT in openapi.yaml!
}
```

But `demo-app/openapi.yaml` only documents:
```yaml
properties:
  id: integer
  name: string
  email: string
  # phone is missing!
```

### Guardian's Action
Since adding a field is **non-breaking**, the guardrails allow auto-fix:
- ✅ Would create a PR to update `openapi.yaml`
- ✅ Simulated (no GitHub token provided)

---

## Running Individual Agents

### Test Discovery Agent
```bash
python tests/test_discovery.py
```

### Test Detective Agent
```bash
python tests/test_detective.py
```

### Test Route Parsing
```bash
python tests/test_route_parsing.py
```

---

## Troubleshooting

### "Connection refused" error
**Problem:** Demo API not running  
**Solution:** Run `run_demo_api.bat` first

### "Module not found" error
**Problem:** Missing dependencies  
**Solution:** 
```bash
pip install -r agents/discovery/requirements.txt
pip install -r agents/detective/requirements.txt
pip install -r agents/action/requirements.txt
```

### No drift detected
**Problem:** OpenAPI file already updated  
**Solution:** Reset `demo-app/openapi.yaml` to remove the `phone` field

---

## Next Steps

### Enable Real GitHub PRs
1. Get a GitHub personal access token
2. Set environment variable:
   ```bash
   set GITHUB_TOKEN=your_token_here
   ```
3. Update `orchestrator.py` with your repo name
4. Run again!

### Enable LLM Analysis
1. Get an Anthropic API key
2. Set environment variable:
   ```bash
   set ANTHROPIC_API_KEY=your_key_here
   ```
3. Run again for smarter analysis!

---

## File Locations

- **Main orchestrator:** `orchestrator.py`
- **Demo API:** `demo-app/server.js`
- **OpenAPI spec:** `demo-app/openapi.yaml`
- **Workflow report:** `workflow_report.json` (generated after run)
- **Agent 1:** `agents/discovery/server.py`
- **Agent 2:** `agents/detective/server.py`
- **Agent 3:** `agents/action/server.py`

---

## Tips

💡 **Tip 1:** Keep the demo API running in one terminal, run the guardian in another

💡 **Tip 2:** Check `workflow_report.json` for detailed logs and analysis

💡 **Tip 3:** Modify `demo-app/server.js` to add/remove fields and test different scenarios

💡 **Tip 4:** The system works great even without API keys (uses fallbacks)

---

Happy drift hunting! 🛡️
