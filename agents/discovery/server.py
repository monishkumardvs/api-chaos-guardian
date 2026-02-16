from mcp.server.fastmcp import FastMCP
import httpx
import json
import re
import os
import tempfile
from git import Repo
from pathlib import Path

# Initialize FastMCP server
mcp = FastMCP("api-discovery-agent")

@mcp.tool()
async def discover_api_endpoints(base_url: str, endpoints: list[str]) -> str:
    """
    Calls live API endpoints and returns actual response schemas.
    
    Args:
        base_url: API base URL (e.g., http://localhost:3000)
        endpoints: List of endpoints to test (e.g., ["/users", "/posts"])
    """
    results = []
    
    async with httpx.AsyncClient() as client:
        for endpoint in endpoints:
            try:
                # Ensure endpoint starts with / if not present
                if not endpoint.startswith("/"):
                    endpoint = f"/{endpoint}"
                
                url = f"{base_url}{endpoint}"
                print(f"Scanning {url}...")
                response = await client.get(url)
                
                # Basic schema extraction (type mapping)
                data = response.json()
                schema = {}
                
                if isinstance(data, list) and len(data) > 0:
                    # Array of objects?
                    item = data[0]
                    if isinstance(item, dict):
                        schema = {
                            "type": "array",
                            "items": {k: type(v).__name__ for k, v in item.items()}
                        }
                    else:
                        schema = {"type": "array", "items": type(item).__name__}
                elif isinstance(data, dict):
                    # Single object
                    schema = {k: type(v).__name__ for k, v in data.items()}
                
                results.append({
                    "endpoint": endpoint,
                    "status": response.status_code,
                    "actual_schema": schema,
                    "raw_sample": data if len(str(data)) < 1000 else "truncated",
                    "success": True
                })
            except Exception as e:
                results.append({
                    "endpoint": endpoint,
                    "error": str(e),
                    "success": False
                })
    
    return json.dumps(results, indent=2)

@mcp.tool()
async def scan_github_repo(repo_url: str, branch: str = "main") -> str:
    """
    Clones a GitHub repository and finds API route definitions.
    
    Args:
        repo_url: GitHub repository URL (e.g., https://github.com/user/repo)
        branch: Branch to scan (default: main)
    
    Returns:
        JSON list of discovered endpoints
    """
    endpoints = []
    temp_dir = None
    
    try:
        # Clone repo to temp directory
        temp_dir = tempfile.mkdtemp()
        print(f"Cloning {repo_url} to {temp_dir}...")
        repo = Repo.clone_from(repo_url, temp_dir, branch=branch, depth=1)
        
        # Find JavaScript files (Express.js routes)
        js_files = list(Path(temp_dir).rglob("*.js"))
        
        # Regex patterns for Express.js routes
        patterns = [
            r'app\.(get|post|put|delete|patch)\s*\(\s*["\']([^"\']+)["\']',  # app.get('/users')
            r'router\.(get|post|put|delete|patch)\s*\(\s*["\']([^"\']+)["\']',  # router.get('/users')
            r'\.route\s*\(\s*["\']([^"\']+)["\']',  # .route('/users')
        ]
        
        for js_file in js_files:
            try:
                with open(js_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    for pattern in patterns:
                        matches = re.finditer(pattern, content)
                        for match in matches:
                            # Extract endpoint path
                            if len(match.groups()) >= 2:
                                method = match.group(1).upper()
                                path = match.group(2)
                            else:
                                method = "GET"
                                path = match.group(1)
                            
                            # Normalize path
                            if not path.startswith('/'):
                                path = f'/{path}'
                            
                            endpoints.append({
                                "method": method,
                                "path": path,
                                "file": str(js_file.relative_to(temp_dir))
                            })
            except Exception as e:
                print(f"Error parsing {js_file}: {e}")
                continue
        
        # Remove duplicates
        unique_endpoints = []
        seen = set()
        for ep in endpoints:
            key = f"{ep['method']}:{ep['path']}"
            if key not in seen:
                seen.add(key)
                unique_endpoints.append(ep)
        
        return json.dumps({
            "repo": repo_url,
            "branch": branch,
            "endpoints_found": len(unique_endpoints),
            "endpoints": unique_endpoints
        }, indent=2)
        
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "repo": repo_url,
            "success": False
        }, indent=2)
    finally:
        # Cleanup temp directory
        if temp_dir and os.path.exists(temp_dir):
            import shutil
            try:
                shutil.rmtree(temp_dir)
            except:
                pass


if __name__ == "__main__":
    mcp.run()
