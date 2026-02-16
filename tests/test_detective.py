import asyncio
import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.detective.server import analyze_drift

async def test_detective():
    print("=" * 60)
    print("TEST: Detective Agent - Drift Analysis")
    print("=" * 60)
    
    # Simulate actual schema from Discovery Agent (includes 'phone' field)
    actual_schema = {
        "type": "array",
        "items": {
            "id": "int",
            "name": "str",
            "email": "str",
            "phone": "str"  # This field is NOT in openapi.yaml
        }
    }
    
    openapi_path = "C:/Users/22211/OneDrive/Documents/API CHAOS GUARDIAN/api-chaos-guardian/demo-app/openapi.yaml"
    
    print("\n📊 Testing drift detection for /users endpoint...")
    print(f"Actual schema includes: {list(actual_schema['items'].keys())}")
    print(f"OpenAPI file: {openapi_path}")
    
    result = await analyze_drift(
        actual_schema_json=json.dumps(actual_schema),
        openapi_file_path=openapi_path,
        endpoint="/users",
        method="get"
    )
    
    print("\n📋 Analysis Result:")
    print(result)
    
    # Parse and display key findings
    analysis = json.loads(result)
    
    if analysis.get("drift_detected"):
        print("\n✅ DRIFT DETECTED!")
        print(f"   Added fields: {analysis['differences']['added_fields']}")
        print(f"   Removed fields: {analysis['differences']['removed_fields']}")
        print(f"   Breaking change: {analysis['is_breaking_change']}")
        print(f"   Severity: {analysis['severity']}")
        print(f"   Recommendation: {analysis['recommendation']}")
        print(f"\n💡 Reasoning: {analysis['llm_reasoning']}")
    else:
        print("\n✅ No drift detected")
    
    print("\n" + "=" * 60)
    print("Detective Agent Day 4 - COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_detective())
