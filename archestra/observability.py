"""
Archestra Observability Utilities
Execution tracing and metrics collection for API Chaos Guardian
"""

import json
from datetime import datetime
from typing import Dict, Any, List
from dataclasses import dataclass, asdict, field


@dataclass
class ExecutionStep:
    """Single step in workflow execution"""
    step_name: str
    agent: str
    timestamp: str
    duration_ms: float
    inputs: Dict[str, Any]
    outputs: Dict[str, Any]
    success: bool
    error: str = None


@dataclass
class PolicyDecisionLog:
    """Log of policy evaluation"""
    timestamp: str
    policy_name: str
    decision: str
    reason: str
    severity: str


@dataclass
class ExecutionTrace:
    """Complete execution trace for a workflow run"""
    workflow_id: str
    start_time: str
    end_time: str = None
    status: str = "running"  # running, completed, failed
    steps: List[ExecutionStep] = field(default_factory=list)
    policy_decisions: List[PolicyDecisionLog] = field(default_factory=list)
    metrics: Dict[str, Any] = field(default_factory=dict)
    
    def log_step(self, step_name: str, agent: str, inputs: Dict, outputs: Dict, 
                 duration_ms: float, success: bool = True, error: str = None):
        """
        Log a workflow step.
        
        Args:
            step_name: Name of the step (e.g., "discovery", "detective")
            agent: Agent that executed the step
            inputs: Input data for the step
            outputs: Output data from the step
            duration_ms: Execution duration in milliseconds
            success: Whether step succeeded
            error: Error message if failed
        """
        step = ExecutionStep(
            step_name=step_name,
            agent=agent,
            timestamp=datetime.now().isoformat(),
            duration_ms=duration_ms,
            inputs=inputs,
            outputs=outputs,
            success=success,
            error=error
        )
        self.steps.append(step)
    
    def log_policy_decision(self, policy_name: str, decision: str, reason: str, severity: str):
        """
        Log a policy evaluation decision.
        
        Args:
            policy_name: Name of the policy
            decision: Decision made (allow/deny/escalate)
            reason: Reason for the decision
            severity: Severity level
        """
        decision_log = PolicyDecisionLog(
            timestamp=datetime.now().isoformat(),
            policy_name=policy_name,
            decision=decision,
            reason=reason,
            severity=severity
        )
        self.policy_decisions.append(decision_log)
    
    def complete(self, status: str = "completed"):
        """
        Mark trace as complete.
        
        Args:
            status: Final status (completed/failed)
        """
        self.end_time = datetime.now().isoformat()
        self.status = status
        
        # Calculate metrics
        total_duration = sum(step.duration_ms for step in self.steps)
        self.metrics = {
            "total_duration_ms": total_duration,
            "total_steps": len(self.steps),
            "successful_steps": sum(1 for s in self.steps if s.success),
            "failed_steps": sum(1 for s in self.steps if not s.success),
            "policy_evaluations": len(self.policy_decisions),
            "agents_used": list(set(s.agent for s in self.steps))
        }
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert trace to dictionary for JSON export"""
        return {
            "workflow_id": self.workflow_id,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "status": self.status,
            "steps": [asdict(step) for step in self.steps],
            "policy_decisions": [asdict(decision) for decision in self.policy_decisions],
            "metrics": self.metrics
        }


class TraceExporter:
    """Export execution traces to various formats"""
    
    @staticmethod
    def to_json(trace: ExecutionTrace, filepath: str):
        """
        Export trace to JSON file.
        
        Args:
            trace: Execution trace to export
            filepath: Output file path
        """
        with open(filepath, 'w') as f:
            json.dump(trace.to_dict(), f, indent=2)
    
    @staticmethod
    def to_console(trace: ExecutionTrace):
        """
        Print trace summary to console.
        
        Args:
            trace: Execution trace to print
        """
        print("\n" + "="*60)
        print("📊 EXECUTION TRACE SUMMARY")
        print("="*60)
        print(f"Workflow ID: {trace.workflow_id}")
        print(f"Status: {trace.status}")
        print(f"Duration: {trace.metrics.get('total_duration_ms', 0):.2f}ms")
        print(f"\nSteps Executed: {trace.metrics.get('total_steps', 0)}")
        
        for i, step in enumerate(trace.steps, 1):
            status_icon = "✅" if step.success else "❌"
            print(f"  {i}. {status_icon} {step.step_name} ({step.agent}) - {step.duration_ms:.2f}ms")
        
        if trace.policy_decisions:
            print(f"\nPolicy Decisions: {len(trace.policy_decisions)}")
            for decision in trace.policy_decisions:
                decision_icon = "✅" if decision.decision == "allow" else "⚠️" if decision.decision == "escalate" else "❌"
                print(f"  {decision_icon} {decision.policy_name}: {decision.decision}")
                print(f"     Reason: {decision.reason}")
        
        print("="*60 + "\n")


class MetricsCollector:
    """Collect and aggregate metrics across workflow runs"""
    
    def __init__(self):
        self.runs: List[ExecutionTrace] = []
    
    def add_run(self, trace: ExecutionTrace):
        """Add a workflow run to metrics"""
        self.runs.append(trace)
    
    def get_summary(self) -> Dict[str, Any]:
        """Get summary metrics across all runs"""
        if not self.runs:
            return {}
        
        total_runs = len(self.runs)
        successful_runs = sum(1 for r in self.runs if r.status == "completed")
        
        avg_duration = sum(r.metrics.get("total_duration_ms", 0) for r in self.runs) / total_runs
        
        return {
            "total_runs": total_runs,
            "successful_runs": successful_runs,
            "failed_runs": total_runs - successful_runs,
            "success_rate": successful_runs / total_runs * 100,
            "avg_duration_ms": avg_duration,
            "total_steps_executed": sum(r.metrics.get("total_steps", 0) for r in self.runs),
            "total_policy_evaluations": sum(r.metrics.get("policy_evaluations", 0) for r in self.runs)
        }
