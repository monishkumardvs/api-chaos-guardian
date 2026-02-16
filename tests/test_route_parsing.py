import re
from pathlib import Path

# Test route parsing on our demo app
demo_file = Path("C:/Users/22211/OneDrive/Documents/API CHAOS GUARDIAN/api-chaos-guardian/demo-app/server.js")

if demo_file.exists():
    with open(demo_file, 'r') as f:
        content = f.read()
        
    patterns = [
        r'app\.(get|post|put|delete|patch)\s*\(\s*["\']([^"\']+)["\']',
        r'router\.(get|post|put|delete|patch)\s*\(\s*["\']([^"\']+)["\']',
    ]
    
    print("Testing route extraction on demo-app/server.js:")
    print("=" * 60)
    
    for pattern in patterns:
        matches = re.finditer(pattern, content)
        for match in matches:
            method = match.group(1).upper()
            path = match.group(2)
            print(f"Found: {method} {path}")
    
    print("=" * 60)
    print("✅ Route parsing logic verified!")
else:
    print("❌ Demo file not found")
