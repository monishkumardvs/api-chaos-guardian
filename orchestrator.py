"""
API Chaos Guardian - Orchestrator
Coordinates Discovery, Detective, and Action agents
"""

import asyncio
import json
import sys
import os
from pathlib import Path

# Add agents to path
sys.path.append(str(Path(__file__).parent))

from agents.discovery.server import discover_api_endpoints
from agents.detective.server import analyze_drift
from agents.action.server import create_pr_for_drift

class APIGuardianOrchestrator:
    """Orchestrates the three-agent workflow."""
    
    def __init__(self, config: dict):
        self.config = config
        self.logs = []
    
    def log(self, message: str, level: str = "INFO"):
        """Log workflow steps."""
        log_entry = f"[{level}] {message}"
        self.logs.append(log_entry)
        print(log_entry)
    
    async def run_workflow(self):
        """Execute the complete API drift detection and remediation workflow."""
        
        self.log("🚀 Starting API Chaos Guardian Workflow", "INFO")
        self.log("=" * 60)
        
        # STEP 1: Discovery
        self.log("\n📡 STEP 1: API Discovery", "INFO")
        self.log(f"Scanning endpoints at {self.config['base_url']}")
        
        discovery_result = await discover_api_endpoints(
            base_url=self.config['base_url'],
            endpoints=self.config['endpoints']
        )
        
        discovery_data = json.loads(discovery_result)
        self.log(f"✅ Discovered {len(discovery_data)} endpoints")
        
        # STEP 2: Drift Detection
        self.log("\n🔍 STEP 2: Drift Detection", "INFO")
        
        drift_results = []
        for endpoint_data in discovery_data:
            if not endpoint_data.get('success'):
                self.log(f"⚠️  Skipping {endpoint_data.get('endpoint')} - scan failed", "WARN")
                continue
            
            endpoint = endpoint_data['endpoint']
            actual_schema = endpoint_data['actual_schema']
            
            self.log(f"Analyzing {endpoint}...")
            
            drift_result = await analyze_drift(
                actual_schema_json=json.dumps(actual_schema),
                openapi_file_path=self.config['openapi_file'],
                endpoint=endpoint,
                method="get"
            )
            
            drift_data = json.loads(drift_result)
            
            if drift_data.get('drift_detected'):
                self.log(f"🚨 DRIFT DETECTED: {endpoint}", "WARN")
                drift_results.append(drift_data)
            else:
                self.log(f"✅ No drift: {endpoint}")
        
        if not drift_results:
            self.log("\n✅ No drift detected across all endpoints!", "INFO")
            return self.generate_report(discovery_data, [], [])
        
        # STEP 3: Action (with Guardrails)
        self.log(f"\n⚡ STEP 3: Taking Action ({len(drift_results)} drifts found)", "INFO")
        
        action_results = []
        for drift in drift_results:
            endpoint = drift['endpoint']
            self.log(f"Processing {endpoint}...")
            
            action_result = await create_pr_for_drift(
                drift_analysis_json=json.dumps(drift),
                repo_name=self.config.get('repo_name', 'demo/repo'),
                openapi_file_path=self.config.get('openapi_file', 'openapi.yaml')
            )
            
            action_data = json.loads(action_result)
            action_results.append(action_data)
            
            action_taken = action_data.get('action_taken')
            if action_taken == "PR_CREATED":
                self.log(f"✅ PR created: {action_data.get('pr_url')}", "INFO")
            elif action_taken == "SIMULATED_PR":
                self.log(f"✅ PR simulated (no GitHub token)", "INFO")
            elif action_taken == "ISSUE_CREATED":
                self.log(f"⚠️  Issue created (guardrails blocked auto-fix)", "WARN")
            else:
                self.log(f"❌ Action failed: {action_data.get('error')}", "ERROR")
        
        # Final Report
        return self.generate_report(discovery_data, drift_results, action_results)
    
    def generate_report(self, discovery, drifts, actions):
        """Generate final workflow report."""
        
        self.log("\n" + "=" * 60)
        self.log("📊 WORKFLOW COMPLETE - SUMMARY", "INFO")
        self.log("=" * 60)
        
        report = {
            "workflow": "api-chaos-guardian",
            "timestamp": __import__('datetime').datetime.now().isoformat(),
            "summary": {
                "endpoints_scanned": len(discovery),
                "drifts_detected": len(drifts),
                "actions_taken": len(actions),
                "prs_created": sum(1 for a in actions if a.get('action_taken') in ['PR_CREATED', 'SIMULATED_PR']),
                "issues_created": sum(1 for a in actions if a.get('action_taken') == 'ISSUE_CREATED')
            },
            "discovery_results": discovery,
            "drift_analyses": drifts,
            "actions": actions,
            "logs": self.logs
        }
        
        self.log(f"Endpoints scanned: {report['summary']['endpoints_scanned']}")
        self.log(f"Drifts detected: {report['summary']['drifts_detected']}")
        self.log(f"PRs created: {report['summary']['prs_created']}")
        self.log(f"Issues created: {report['summary']['issues_created']}")
        
        return report

async def main():
    """Run the orchestrator with demo configuration."""
    
    config = {
        "base_url": "http://localhost:3000",
        "endpoints": ["/users", "/posts", "/comments"],
        "openapi_file": "C:/Users/22211/OneDrive/Documents/API CHAOS GUARDIAN/api-chaos-guardian/demo-app/openapi.yaml",
        "repo_name": "demo/api-chaos-guardian"
    }
    
    orchestrator = APIGuardianOrchestrator(config)
    report = await orchestrator.run_workflow()
    
    # Save report
    report_path = Path("C:/Users/22211/OneDrive/Documents/API CHAOS GUARDIAN/api-chaos-guardian/workflow_report.json")
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n📄 Full report saved to: {report_path}")
    print("\n🎉 API Chaos Guardian workflow complete!")

if __name__ == "__main__":
    asyncio.run(main())
