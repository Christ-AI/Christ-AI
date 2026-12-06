"""Démonstration de bout en bout avec le catalogue fourni."""
import asyncio
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    directory = Path(__file__).resolve().parent
    params = StdioServerParameters(command=sys.executable, args=[str(directory / "server.py")],
                                   env={"CATALOG_CSV": str(directory / "sample_data.csv")})
    async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        schema = await session.call_tool("describe_schema", {})
        assert not schema.isError and "quantity" in schema.content[0].text
        query = "SELECT region, SUM(quantity) AS units FROM catalog GROUP BY region ORDER BY region"
        result = await session.call_tool("run_query", {"sql": query})
        assert not result.isError
        rows = [json.loads(item.text) for item in result.content]
        assert rows == [{"region": "East", "units": 120}, {"region": "North", "units": 450},
                        {"region": "South", "units": 125}]
        for row in rows:
            print(f"{row['region']}: {row['units']}")


if __name__ == "__main__":
    asyncio.run(main())
