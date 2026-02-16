# Quick Start Guide

## 🚀 Run the Demo in 3 Steps

### Step 1: Start the Demo API
```bash
cd demo-app
node server.js
```

Leave this running in one terminal.

### Step 2: Run the Orchestrator
Open a new terminal:
```bash
cd api-chaos-guardian
python orchestrator.py
```

### Step 3: Check the Results
Look for:
- ✅ Drift detected on `/users` endpoint
- 📄 `workflow_report.json` generated
- 🎉 Success message

---

## 🧪 Run Individual Agent Tests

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

## 🔧 Configuration

Edit `orchestrator.py` to customize:

```python
config = {
    "base_url": "http://localhost:3000",  # Your API URL
    "endpoints": ["/users", "/posts"],     # Endpoints to scan
    "openapi_file": "path/to/openapi.yaml",
    "repo_name": "username/repo-name"      # For GitHub PRs
}
```

---

## 🐛 Troubleshooting

**API not responding?**
- Make sure `node server.js` is running
- Check `http://localhost:3000` in your browser

**Import errors?**
- Run `pip install -r agents/*/requirements.txt`

**No drift detected?**
- The `/users` endpoint should have a `phone` field
- Check `demo-app/openapi.yaml` doesn't include `phone`

---

## 📊 Understanding the Output

The workflow report (`workflow_report.json`) contains:
- `discovery_results`: Raw API responses
- `drift_analyses`: Detailed diff for each endpoint
- `actions`: PRs created or issues escalated
- `logs`: Full execution trace

---

## 🎯 Next Steps

1. **Add your own API** - Update config with your API URL
2. **Set GitHub token** - Enable real PR creation
3. **Add Anthropic key** - Get LLM-powered analysis
4. **Customize guardrails** - Edit `agents/action/server.py`

Happy drift hunting! 🛡️
