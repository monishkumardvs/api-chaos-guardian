"""
Test Archestra Integration
Verify MCPOrchestra-style coordination and policy enforcement
"""

import pytest
import asyncio
import sys
from pathlib import Path

# Add project to path
sys.path.append(str(Path(__file__).parent.parent))

from archestra_orchestrator import APIGuardianArchestra
from archestra.policies import PolicyEngine, PolicyDecision
from archestra.observability import ExecutionTrace


class TestArchestraIntegration:
    """Test Archestra orchestration integration"""
    
    def test_orchestrator_initialization(self):
        """Test that Archestra orchestrator initializes correctly"""
        orchestrator = APIGuardianArchestra()
        
        assert orchestrator is not None
        assert orchestrator.policy_engine is not None
        assert orchestrator.metrics_collector is not None
        assert orchestrator.config is not None
    
    def test_policy_engine_loaded(self):
        """Test that policy engine has all 4 policies"""
        orchestrator = APIGuardianArchestra()
        
        # Should have 4 policies
        assert len(orchestrator.policy_engine.policies) == 4
        
        # Check policy types
        policy_names = [p.__class__.__name__ for p in orchestrator.policy_engine.policies]
        assert "NoAutoMergePolicy" in policy_names
        assert "BlockBreakingChangesPolicy" in policy_names
        assert "RequireApprovalForProdPolicy" in policy_names
        assert "RateLimitPolicy" in policy_names
    
    def test_execution_trace_creation(self):
        """Test that execution trace is created correctly"""
        trace = ExecutionTrace(
            workflow_id="test_workflow",
            start_time="2026-02-04T19:00:00"
        )
        
        assert trace.workflow_id == "test_workflow"
        assert trace.status == "running"
        assert len(trace.steps) == 0
        assert len(trace.policy_decisions) == 0
    
    def test_execution_trace_logging(self):
        """Test that execution trace logs steps correctly"""
        trace = ExecutionTrace(
            workflow_id="test_workflow",
            start_time="2026-02-04T19:00:00"
        )
        
        # Log a step
        trace.log_step(
            step_name="discovery",
            agent="Discovery Agent",
            inputs={"base_url": "http://localhost:3000"},
            outputs={"endpoints": 3},
            duration_ms=100.5,
            success=True
        )
        
        assert len(trace.steps) == 1
        assert trace.steps[0].step_name == "discovery"
        assert trace.steps[0].agent == "Discovery Agent"
        assert trace.steps[0].duration_ms == 100.5
        assert trace.steps[0].success is True
    
    def test_policy_decision_logging(self):
        """Test that policy decisions are logged correctly"""
        trace = ExecutionTrace(
            workflow_id="test_workflow",
            start_time="2026-02-04T19:00:00"
        )
        
        # Log a policy decision
        trace.log_policy_decision(
            policy_name="BlockBreakingChangesPolicy",
            decision="allow",
            reason="Non-breaking change",
            severity="info"
        )
        
        assert len(trace.policy_decisions) == 1
        assert trace.policy_decisions[0].policy_name == "BlockBreakingChangesPolicy"
        assert trace.policy_decisions[0].decision == "allow"
    
    def test_trace_completion(self):
        """Test that trace completion calculates metrics"""
        trace = ExecutionTrace(
            workflow_id="test_workflow",
            start_time="2026-02-04T19:00:00"
        )
        
        # Add some steps
        trace.log_step("step1", "Agent1", {}, {}, 100, True)
        trace.log_step("step2", "Agent2", {}, {}, 200, True)
        
        # Complete trace
        trace.complete(status="completed")
        
        assert trace.status == "completed"
        assert trace.end_time is not None
        assert trace.metrics["total_duration_ms"] == 300
        assert trace.metrics["total_steps"] == 2
        assert trace.metrics["successful_steps"] == 2


class TestPolicyEngine:
    """Test policy engine functionality"""
    
    def test_policy_evaluation(self):
        """Test that policies are evaluated correctly"""
        engine = PolicyEngine()
        
        # Test with non-breaking change
        context = {
            "drift_analysis": {
                "differences": {
                    "added_fields": ["phone"],
                    "removed_fields": [],
                    "changed_types": []
                },
                "severity": "low"
            },
            "endpoint": "/users"
        }
        
        decision, results = engine.evaluate_all(context)
        
        # Should have results from all 4 policies
        assert len(results) == 4
        
        # NoAutoMergePolicy should deny (always denies)
        # But final decision should be DENY (most restrictive)
        assert decision == PolicyDecision.DENY
    
    def test_breaking_change_escalation(self):
        """Test that breaking changes are escalated"""
        engine = PolicyEngine()
        
        # Test with breaking change (removed field)
        context = {
            "drift_analysis": {
                "differences": {
                    "added_fields": [],
                    "removed_fields": ["email"],
                    "changed_types": []
                },
                "severity": "high"
            },
            "endpoint": "/users"
        }
        
        decision, results = engine.evaluate_all(context)
        
        # Should escalate due to breaking change
        assert decision in [PolicyDecision.ESCALATE, PolicyDecision.DENY]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
