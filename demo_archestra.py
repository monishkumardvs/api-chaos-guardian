"""
API Chaos Guardian - Archestra Demo Script
Interactive demonstration of Archestra orchestration features

This script showcases:
- Real-time execution tracing
- Policy enforcement in action
- Observability dashboard integration
- Enterprise-ready governance
"""

import asyncio
import time
from pathlib import Path
from archestra_orchestrator import APIGuardianArchestra


def print_banner():
    """Print demo banner"""
    print("\n" + "="*60)
    print("🎯 API CHAOS GUARDIAN - ARCHESTRA DEMO")
    print("="*60)
    print("\nThis demo showcases Archestra orchestration features:")
    print("  ✅ Multi-agent coordination (Discovery → Detective → Action)")
    print("  ✅ Real-time execution tracing")
    print("  ✅ Policy enforcement at orchestration level")
    print("  ✅ Observability dashboard integration")
    print("  ✅ Enterprise-ready governance")
    print("\n" + "="*60 + "\n")


def print_step(step_num: int, title: str, description: str):
    """Print demo step"""
    print(f"\n{'='*60}")
    print(f"STEP {step_num}: {title}")
    print(f"{'='*60}")
    print(f"{description}\n")
    time.sleep(1)


async def run_demo():
    """Run the interactive demo"""
    
    print_banner()
    
    # Step 1: Setup
    print_step(
        1,
        "Setup",
        "Initializing Archestra orchestrator with policy engine..."
    )
    
    config = {
        "base_url": "http://localhost:3000",
        "endpoints": ["/users", "/posts", "/comments"],
        "openapi_file": "C:/Users/22211/OneDrive/Documents/API CHAOS GUARDIAN/api-chaos-guardian/demo-app/openapi.yaml",
        "repo_name": "demo/api-chaos-guardian",
        "trace_output": "archestra_trace.json"
    }
    
    orchestrator = APIGuardianArchestra()
    print("✅ Archestra orchestrator initialized")
    print(f"✅ Policy engine loaded with {len(orchestrator.policy_engine.policies)} policies")
    
    # Step 2: Run workflow
    print_step(
        2,
        "Execute Workflow",
        "Running complete workflow with Archestra orchestration...\n"
        "Watch for:\n"
        "  • Discovery Agent scanning endpoints\n"
        "  • Detective Agent analyzing drift\n"
        "  • Policy Engine evaluating guardrails\n"
        "  • Action Agent creating PRs or escalating"
    )
    
    report = await orchestrator.run_workflow(config)
    
    # Step 3: Review results
    print_step(
        3,
        "Review Results",
        "Examining workflow outcomes and policy decisions..."
    )
    
    print("\n📊 WORKFLOW SUMMARY:")
    print(f"  • Endpoints scanned: {report['summary']['endpoints_scanned']}")
    print(f"  • Drifts detected: {report['summary']['drifts_detected']}")
    print(f"  • Policy evaluations: {report['summary']['policy_evaluations']}")
    print(f"  • PRs created: {report['summary']['prs_created']}")
    print(f"  • Issues created: {report['summary']['issues_created']}")
    
    # Step 4: Observability
    print_step(
        4,
        "Observability",
        "Execution trace has been saved for dashboard visualization..."
    )
    
    trace_path = Path("archestra_trace.json")
    if trace_path.exists():
        print(f"✅ Execution trace: {trace_path}")
        print(f"✅ Total steps: {report['execution_trace']['metrics']['total_steps']}")
        print(f"✅ Total duration: {report['execution_trace']['metrics']['total_duration_ms']:.2f}ms")
        print(f"✅ Agents used: {', '.join(report['execution_trace']['metrics']['agents_used'])}")
    
    # Step 5: Policy decisions
    if report.get('policy_decisions'):
        print_step(
            5,
            "Policy Decisions",
            "Reviewing orchestration-level policy enforcement..."
        )
        
        for policy_result in report['policy_decisions']:
            endpoint = policy_result['endpoint']
            decision = policy_result['decision']
            
            print(f"\n🔍 Endpoint: {endpoint}")
            print(f"   Decision: {decision.value.upper()}")
            
            for eval in policy_result['policy_evaluations']:
                icon = "✅" if eval['decision'] == 'allow' else "⚠️" if eval['decision'] == 'escalate' else "❌"
                print(f"   {icon} {eval['policy']}: {eval['decision']}")
                print(f"      → {eval['reason']}")
    
    # Final summary
    print("\n" + "="*60)
    print("🏆 DEMO COMPLETE - KEY TAKEAWAYS")
    print("="*60)
    print("\n1. ARCHESTRA ORCHESTRATION:")
    print("   • Coordinates 3 MCP agents seamlessly")
    print("   • No changes to existing agent code")
    print("   • Clean separation of concerns")
    
    print("\n2. OBSERVABILITY:")
    print("   • Full execution tracing with timestamps")
    print("   • Step-by-step input/output logging")
    print("   • Performance metrics collected")
    
    print("\n3. POLICY ENFORCEMENT:")
    print("   • 4 orchestration-level policies")
    print("   • Breaking changes escalated automatically")
    print("   • Enterprise-ready governance")
    
    print("\n4. PRODUCTION-READY:")
    print("   • Error handling and logging")
    print("   • Audit trail for compliance")
    print("   • Dashboard-ready data export")
    
    print("\n" + "="*60)
    print("\n📁 Generated Files:")
    print(f"   • archestra_trace.json - Execution trace")
    print(f"   • workflow_report_archestra.json - Complete report")
    
    print("\n🌐 Next Steps:")
    print("   • Open dashboard.html to visualize execution")
    print("   • Review archestra_trace.json for detailed logs")
    print("   • Customize policies in archestra/config.yaml")
    
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    print("\n🚀 Starting Archestra Demo...\n")
    print("⚠️  Make sure demo API is running at http://localhost:3000")
    print("   (Run: run_demo_api.bat)\n")
    
    input("Press Enter to start demo...")
    
    asyncio.run(run_demo())
    
    print("\n✅ Demo complete! Thank you for watching.\n")
