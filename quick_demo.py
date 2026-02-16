"""
Quick Archestra Demo - Generates visual output for screenshots
Run this to demonstrate orchestration patterns for hackathon judges
"""

import sys
import json
from datetime import datetime
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from archestra.policies import PolicyEngine, PolicyDecision
from archestra.observability import ExecutionTrace, MetricsCollector

def print_banner():
    print("\n" + "="*70)
    print("  🛡️  API CHAOS GUARDIAN - ARCHESTRA ORCHESTRATION DEMO")
    print("  📅 ", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*70)

def print_section(title, emoji="📍"):
    print(f"\n{emoji} {title}")
    print("-" * 50)

def demo_workflow():
    """Demonstrate Archestra orchestration patterns"""
    
    print_banner()
    
    # Initialize components
    print_section("STEP 1: Initialize Archestra Components", "🔧")
    
    policy_engine = PolicyEngine()
    metrics = MetricsCollector()
    trace = ExecutionTrace(
        workflow_id=f"demo_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        start_time=datetime.now().isoformat()
    )
    
    print(f"  ✅ Policy Engine loaded with {len(policy_engine.policies)} policies:")
    for policy in policy_engine.policies:
        print(f"     • {policy.__class__.__name__}")
    print(f"  ✅ Execution Trace initialized")
    print(f"  ✅ Metrics Collector ready")
    
    # Simulate Discovery Agent
    print_section("STEP 2: Discovery Agent - Scan API", "📡")
    
    discovery_output = {
        "endpoints": [
            {"path": "/users", "method": "GET", "status": 200},
            {"path": "/posts", "method": "GET", "status": 200},
            {"path": "/health", "method": "GET", "status": 200}
        ],
        "schemas_discovered": 3
    }
    
    trace.log_step(
        step_name="discovery",
        agent="Discovery Agent",
        inputs={"base_url": "http://localhost:3001", "endpoints": ["/users", "/posts", "/health"]},
        outputs=discovery_output,
        duration_ms=245.3,
        success=True
    )
    
    print(f"  🌐 Base URL: http://localhost:3001")
    print(f"  📊 Endpoints scanned: {len(discovery_output['endpoints'])}")
    for ep in discovery_output['endpoints']:
        print(f"     • {ep['method']} {ep['path']} → {ep['status']}")
    print(f"  ⏱️  Duration: 245.3ms")
    
    # Simulate Detective Agent
    print_section("STEP 3: Detective Agent - Analyze Drift", "🔍")
    
    drift_analysis = {
        "endpoint": "/users",
        "has_drift": True,
        "is_breaking": False,
        "differences": {
            "added_fields": ["phone", "created_at"],
            "removed_fields": [],
            "changed_types": []
        },
        "severity": "low",
        "recommendation": "Safe to auto-update documentation"
    }
    
    trace.log_step(
        step_name="detection",
        agent="Detective Agent",
        inputs={"endpoint": "/users", "openapi_path": "demo-app/openapi.yaml"},
        outputs=drift_analysis,
        duration_ms=189.7,
        success=True
    )
    
    print(f"  🎯 Analyzing: /users endpoint")
    print(f"  {'🚨 DRIFT DETECTED!' if drift_analysis['has_drift'] else '✅ No drift'}")
    print(f"  📋 Differences:")
    print(f"     + Added fields: {drift_analysis['differences']['added_fields']}")
    print(f"     - Removed fields: {drift_analysis['differences']['removed_fields']}")
    print(f"     ~ Changed types: {drift_analysis['differences']['changed_types']}")
    print(f"  ⚠️  Severity: {drift_analysis['severity'].upper()}")
    print(f"  💡 Recommendation: {drift_analysis['recommendation']}")
    print(f"  ⏱️  Duration: 189.7ms")
    
    # Policy Evaluation
    print_section("STEP 4: Policy Engine - Evaluate Guardrails", "🛡️")
    
    context = {
        "drift_analysis": drift_analysis,
        "endpoint": "/users",
        "environment": "development"
    }
    
    decision, policy_results = policy_engine.evaluate_all(context)
    
    trace.log_step(
        step_name="policy_evaluation",
        agent="Policy Engine",
        inputs=context,
        outputs={"decision": decision.value, "evaluations": len(policy_results)},
        duration_ms=12.4,
        success=True
    )
    
    print(f"  📋 Evaluating {len(policy_results)} policies:")
    for result in policy_results:
        status = "✅" if result["decision"] == "allow" else "⚠️" if result["decision"] == "escalate" else "❌"
        print(f"     {status} {result['policy']}: {result['decision'].upper()}")
        print(f"        └─ {result['reason']}")
    
    # Log policy decisions to trace
    for result in policy_results:
        trace.log_policy_decision(
            policy_name=result["policy"],
            decision=result["decision"],
            reason=result["reason"],
            severity=result.get("severity", "info")
        )
    
    print(f"\n  🎯 FINAL DECISION: {decision.value.upper()}")
    print(f"  ⏱️  Duration: 12.4ms")
    
    # Action Agent
    print_section("STEP 5: Action Agent - Execute Remediation", "⚡")
    
    if decision == PolicyDecision.DENY:
        action_result = {
            "action": "blocked",
            "reason": "Policy denied auto-action",
            "requires_human_review": True
        }
        print(f"  🚫 Action BLOCKED by policy")
        print(f"  👤 Requires human review")
    elif decision == PolicyDecision.ESCALATE:
        action_result = {
            "action": "issue_created",
            "issue_url": "https://github.com/user/repo/issues/42",
            "requires_approval": True
        }
        print(f"  📝 GitHub Issue created for review")
        print(f"  🔗 Issue URL: {action_result['issue_url']}")
    else:
        action_result = {
            "action": "pr_created",
            "pr_url": "https://github.com/user/repo/pull/123",
            "draft": True
        }
        print(f"  ✅ Draft PR created (simulated)")
        print(f"  🔗 PR URL: {action_result['pr_url']}")
    
    trace.log_step(
        step_name="action",
        agent="Action Agent",
        inputs={"drift": drift_analysis, "policy_decision": decision.value},
        outputs=action_result,
        duration_ms=156.2,
        success=True
    )
    
    print(f"  ⏱️  Duration: 156.2ms")
    
    # Complete trace
    trace.complete(status="completed")
    
    # Summary
    print_section("WORKFLOW COMPLETE", "🎉")
    
    print(f"\n  📊 EXECUTION METRICS:")
    print(f"     • Total Duration: {trace.metrics['total_duration_ms']:.1f}ms")
    print(f"     • Steps Executed: {trace.metrics['total_steps']}")
    print(f"     • Successful Steps: {trace.metrics['successful_steps']}")
    print(f"     • Policy Evaluations: {len(trace.policy_decisions)}")
    print(f"     • Workflow ID: {trace.workflow_id}")
    
    # Export trace
    trace_path = Path("archestra_trace.json")
    trace_dict = trace.to_dict()
    with open(trace_path, "w") as f:
        json.dump(trace_dict, f, indent=2, default=str)
    
    print(f"\n  📄 Trace exported to: {trace_path}")
    
    print("\n" + "="*70)
    print("  ✨ ARCHESTRA ORCHESTRATION SUCCESSFUL")
    print("  🏆 Ready for hackathon judges!")
    print("="*70 + "\n")
    
    return trace_dict

if __name__ == "__main__":
    demo_workflow()
