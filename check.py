"""Exercise the actual MCP transport with synthetic data only."""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server = StdioServerParameters(command=sys.executable,
                                   args=[str(Path(__file__).with_name("demo.py"))])
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            assert [tool.name for tool in tools] == ["review_snapshot"]
            assert not tools[0].inputSchema.get("properties")
            result = await session.call_tool("review_snapshot", {})
            assert not result.isError
            data = json.loads(result.content[0].text)
            assert set(data) == {"scope", "G1", "E1", "D1", "U1"}
            assert data["E1"]["state"] == "report-only"
            assert data["D1"]["assignment"] == "unknown"
            assert data["U1"]["mfa_registered"] == 9
            assert data["G1"]["direct_project_role"] == "roles/editor"
            print("PASS: one tool, zero inputs, four fictional observations")


if __name__ == "__main__":
    asyncio.run(main())
