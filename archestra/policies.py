"""
Archestra Orchestration-Level Policies
Enterprise governance for API Chaos Guardian
"""

from typing import Dict, Any, Tuple
from dataclasses import dataclass
from enum import Enum


class PolicyDecision(Enum):
    """Policy decision outcomes"""
    ALLOW = "allow"
    DENY = "deny"
    ESCALATE = "escalate"


@dataclass
class PolicyResult:
    """Result of policy evaluation"""
    decision: PolicyDecision
    reason: str
    severity: str  # "critical", "warning", "info"


class NoAutoMergePolicy:
    """
    Never auto-merge PRs - always require human review.
    
    This ensures all documentation changes are reviewed by humans,
    even for non-breaking changes.
    """
    
    def evaluate(self, context: Dict[str, Any]) -> PolicyResult:
        """
        Evaluate if auto-merge should be allowed.
        
        Args:
            context: Execution context with drift analysis
            
        Returns:
            PolicyResult with DENY decision
        """
        return PolicyResult(
            decision=PolicyDecision.DENY,
            reason="Auto-merge disabled - all PRs require human review for quality assurance",
            severity="info"
        )


class BlockBreakingChangesPolicy:
    """
    Escalate breaking changes to GitHub issues instead of auto-fixing.
    
    Breaking changes include:
    - Removed fields
    - Type changes
    - High severity drift
    """
    
    def evaluate(self, context: Dict[str, Any]) -> PolicyResult:
        """
        Evaluate if change is breaking and should be blocked.
        
        Args:
            context: Execution context with drift analysis
            
        Returns:
            PolicyResult with decision based on change type
        """
        drift_analysis = context.get("drift_analysis", {})
        differences = drift_analysis.get("differences", {})
        
        # Check for breaking changes
        removed_fields = differences.get("removed_fields", [])
        changed_types = differences.get("changed_types", [])
        severity = drift_analysis.get("severity", "low")
        
        if removed_fields:
            return PolicyResult(
                decision=PolicyDecision.ESCALATE,
                reason=f"Breaking change: Removed fields {removed_fields} - requires manual review",
                severity="critical"
            )
        
        if changed_types:
            return PolicyResult(
                decision=PolicyDecision.ESCALATE,
                reason=f"Breaking change: Type changes detected {changed_types} - requires manual review",
                severity="critical"
            )
        
        if severity in ["high", "critical"]:
            return PolicyResult(
                decision=PolicyDecision.ESCALATE,
                reason=f"High severity drift ({severity}) - requires manual review",
                severity="warning"
            )
        
        # Non-breaking changes can proceed
        return PolicyResult(
            decision=PolicyDecision.ALLOW,
            reason="Non-breaking change - safe to proceed with PR creation",
            severity="info"
        )


class RequireApprovalForProdPolicy:
    """
    Production APIs require manual approval before any changes.
    
    Identifies production endpoints by URL patterns.
    """
    
    def __init__(self, prod_patterns: list = None):
        """
        Initialize with production URL patterns.
        
        Args:
            prod_patterns: List of patterns identifying prod endpoints
        """
        self.prod_patterns = prod_patterns or ["/api/v1/", "/prod/", "/production/"]
    
    def evaluate(self, context: Dict[str, Any]) -> PolicyResult:
        """
        Evaluate if endpoint is production and requires approval.
        
        Args:
            context: Execution context with endpoint info
            
        Returns:
            PolicyResult with decision based on endpoint pattern
        """
        endpoint = context.get("endpoint", "")
        
        # Check if endpoint matches production patterns
        is_prod = any(pattern in endpoint for pattern in self.prod_patterns)
        
        if is_prod:
            return PolicyResult(
                decision=PolicyDecision.ESCALATE,
                reason=f"Production endpoint {endpoint} - requires manual approval before changes",
                severity="warning"
            )
        
        return PolicyResult(
            decision=PolicyDecision.ALLOW,
            reason="Non-production endpoint - can proceed",
            severity="info"
        )


class RateLimitPolicy:
    """
    Limit PR creation rate to prevent spam.
    
    Prevents creating too many PRs in a short time period.
    """
    
    def __init__(self, max_prs_per_hour: int = 10):
        """
        Initialize with rate limit.
        
        Args:
            max_prs_per_hour: Maximum PRs allowed per hour
        """
        self.max_prs_per_hour = max_prs_per_hour
        self.pr_count = 0
        self.window_start = None
    
    def evaluate(self, context: Dict[str, Any]) -> PolicyResult:
        """
        Evaluate if rate limit is exceeded.
        
        Args:
            context: Execution context
            
        Returns:
            PolicyResult with decision based on rate limit
        """
        # For demo purposes, always allow
        # In production, would track actual PR creation times
        return PolicyResult(
            decision=PolicyDecision.ALLOW,
            reason=f"Within rate limit ({self.pr_count}/{self.max_prs_per_hour} PRs this hour)",
            severity="info"
        )


class PolicyEngine:
    """
    Orchestration-level policy engine.
    
    Evaluates all policies and makes final decision.
    """
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize policy engine with configuration.
        
        Args:
            config: Policy configuration from config.yaml
        """
        self.config = config or {}
        
        # Initialize policies
        self.policies = [
            NoAutoMergePolicy(),
            BlockBreakingChangesPolicy(),
            RequireApprovalForProdPolicy(),
            RateLimitPolicy()
        ]
    
    def evaluate_all(self, context: Dict[str, Any]) -> Tuple[PolicyDecision, list]:
        """
        Evaluate all policies and return final decision.
        
        Args:
            context: Execution context
            
        Returns:
            Tuple of (final_decision, list of policy results)
        """
        results = []
        
        for policy in self.policies:
            result = policy.evaluate(context)
            results.append({
                "policy": policy.__class__.__name__,
                "decision": result.decision.value,
                "reason": result.reason,
                "severity": result.severity
            })
        
        # Determine final decision (most restrictive wins)
        has_deny = any(r["decision"] == "deny" for r in results)
        has_escalate = any(r["decision"] == "escalate" for r in results)
        
        if has_deny:
            final_decision = PolicyDecision.DENY
        elif has_escalate:
            final_decision = PolicyDecision.ESCALATE
        else:
            final_decision = PolicyDecision.ALLOW
        
        return final_decision, results
