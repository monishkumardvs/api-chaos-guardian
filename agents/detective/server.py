from mcp.server.fastmcp import FastMCP
import yaml
import json
import os
from anthropic import Anthropic

# Initialize FastMCP server
mcp = FastMCP("api-detective-agent")

def load_openapi_spec(file_path: str) -> dict:
    """Load and parse OpenAPI YAML file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def extract_schema_from_openapi(openapi_spec: dict, endpoint: str, method: str = "get") -> dict:
    """Extract the documented schema for a specific endpoint."""
    try:
        paths = openapi_spec.get('paths', {})
        endpoint_data = paths.get(endpoint, {})
        method_data = endpoint_data.get(method.lower(), {})
        
        responses = method_data.get('responses', {})
        success_response = responses.get('200', {})
        content = success_response.get('content', {})
        json_content = content.get('application/json', {})
        schema = json_content.get('schema', {})
        
        return schema
    except Exception as e:
        return {"error": f"Failed to extract schema: {str(e)}"}

def compare_schemas(actual: dict, documented: dict) -> dict:
    """Compare actual vs documented schemas and find differences."""
    differences = {
        "added_fields": [],
        "removed_fields": [],
        "type_changes": []
    }
    
    # Handle array types
    actual_items = actual.get("items", {}) if actual.get("type") == "array" else actual
    
    # Extract documented schema properties
    doc_props = {}
    if documented.get("type") == "array":
        doc_items = documented.get("items", {})
        doc_props = doc_items.get("properties", {})
    elif documented.get("type") == "object":
        doc_props = documented.get("properties", {})
    else:
        doc_props = documented.get("properties", {})
    
    # Convert actual schema to comparable format
    actual_props = actual_items if isinstance(actual_items, dict) else {}
    
    # Find added fields (in actual but not in documented)
    for field in actual_props:
        if field not in doc_props:
            differences["added_fields"].append(field)
    
    # Find removed fields (in documented but not in actual)
    for field in doc_props:
        if field not in actual_props:
            differences["removed_fields"].append(field)
    
    # Find type changes
    for field in actual_props:
        if field in doc_props:
            actual_type = actual_props[field]
            doc_type_obj = doc_props[field]
            doc_type = doc_type_obj.get("type", "unknown") if isinstance(doc_type_obj, dict) else str(doc_type_obj)
            
            # Normalize types
            if actual_type != doc_type and actual_type.lower() != doc_type.lower():
                differences["type_changes"].append({
                    "field": field,
                    "actual": actual_type,
                    "documented": doc_type
                })
    
    return differences

@mcp.tool()
async def analyze_drift(
    actual_schema_json: str,
    openapi_file_path: str,
    endpoint: str,
    method: str = "get"
) -> str:
    """
    Compares actual API response with OpenAPI documentation.
    
    Args:
        actual_schema_json: JSON string of actual schema from Discovery Agent
        openapi_file_path: Path to openapi.yaml file
        endpoint: API endpoint path (e.g., /users)
        method: HTTP method (default: get)
    
    Returns:
        JSON drift analysis with LLM reasoning
    """
    try:
        # Parse actual schema
        actual_schema = json.loads(actual_schema_json)
        
        # Load OpenAPI spec
        openapi_spec = load_openapi_spec(openapi_file_path)
        
        # Extract documented schema
        documented_schema = extract_schema_from_openapi(openapi_spec, endpoint, method)
        
        # Compare schemas
        differences = compare_schemas(actual_schema, documented_schema)
        
        # Determine if there's drift
        has_drift = (
            len(differences["added_fields"]) > 0 or
            len(differences["removed_fields"]) > 0 or
            len(differences["type_changes"]) > 0
        )
        
        if not has_drift:
            return json.dumps({
                "endpoint": endpoint,
                "drift_detected": False,
                "message": "No drift detected - documentation matches reality"
            }, indent=2)
        
        # Use LLM to analyze if breaking change
        llm_analysis = await analyze_with_llm(actual_schema, documented_schema, differences)
        
        return json.dumps({
            "endpoint": endpoint,
            "drift_detected": True,
            "documented_schema": documented_schema,
            "actual_schema": actual_schema,
            "differences": differences,
            "severity": llm_analysis.get("severity", "MEDIUM"),
            "is_breaking_change": llm_analysis.get("is_breaking", False),
            "llm_reasoning": llm_analysis.get("reasoning", ""),
            "recommendation": llm_analysis.get("recommendation", "REVIEW")
        }, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "endpoint": endpoint,
            "success": False
        }, indent=2)

async def analyze_with_llm(actual: dict, documented: dict, differences: dict) -> dict:
    """Use Claude to analyze if the change is breaking."""
    
    # Check if API key is available
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    
    if not api_key:
        # Fallback to rule-based analysis
        print("⚠️  No ANTHROPIC_API_KEY found, using rule-based analysis")
        return rule_based_analysis(differences)
    
    try:
        client = Anthropic(api_key=api_key)
        
        prompt = f"""You are an API compatibility expert. Analyze this API schema change:

Documented schema: {json.dumps(documented, indent=2)}
Actual schema: {json.dumps(actual, indent=2)}
Differences: {json.dumps(differences, indent=2)}

Determine:
1. Is this a BREAKING change? (yes/no)
2. Severity: LOW/MEDIUM/HIGH
3. Reason (2-3 sentences explaining why)
4. Recommendation: AUTO_FIX or ESCALATE

Breaking changes include:
- Removing fields that clients depend on
- Changing field types
- Changing required/optional status

Non-breaking changes include:
- Adding new optional fields
- Adding new endpoints
- Updating descriptions

Respond in JSON format:
{{
  "is_breaking": true/false,
  "severity": "LOW/MEDIUM/HIGH",
  "reasoning": "explanation here",
  "recommendation": "AUTO_FIX or ESCALATE"
}}"""

        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        
        response_text = message.content[0].text
        
        # Extract JSON from response
        import re
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            return json.loads(json_match.group())
        else:
            return rule_based_analysis(differences)
            
    except Exception as e:
        print(f"LLM analysis failed: {e}")
        return rule_based_analysis(differences)

def rule_based_analysis(differences: dict) -> dict:
    """Fallback rule-based analysis when LLM is not available."""
    
    has_removed = len(differences["removed_fields"]) > 0
    has_type_changes = len(differences["type_changes"]) > 0
    has_added = len(differences["added_fields"]) > 0
    
    if has_removed or has_type_changes:
        return {
            "is_breaking": True,
            "severity": "HIGH",
            "reasoning": "Removed fields or type changes are breaking changes that will affect existing clients.",
            "recommendation": "ESCALATE"
        }
    elif has_added:
        return {
            "is_breaking": False,
            "severity": "MEDIUM",
            "reasoning": "Adding new fields is backward-compatible. Existing clients will ignore unknown fields.",
            "recommendation": "AUTO_FIX"
        }
    else:
        return {
            "is_breaking": False,
            "severity": "LOW",
            "reasoning": "No significant changes detected.",
            "recommendation": "AUTO_FIX"
        }

if __name__ == "__main__":
    mcp.run()
