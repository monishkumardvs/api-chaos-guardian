import asyncio
import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.discovery.server import discover_api_endpoints

async def test_discovery():
    print("Testing Discovery Agent...")
    base_url = "http://localhost:3000"
    endpoints = ["/users", "/posts", "/comments"]
    
    result = await discover_api_endpoints(base_url, endpoints)
    print("Result:")
    print(result)

if __name__ == "__main__":
    asyncio.run(test_discovery())
