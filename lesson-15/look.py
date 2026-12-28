"""Connects to an MCP server and shows its tools. No AI and no key needed.
Usage: python look.py https://learn.microsoft.com/api/mcp   or   python look.py tickets_server.py
Add the word texts to read the full text of every tool."""
import asyncio, sys
from mcp import Client, StdioServerParameters


def connect(server):
    if server.startswith("https://"):
        return Client(server)
    return Client(StdioServerParameters(command=sys.executable, args=[server]))  # starts the file on this computer


async def main(server):
    async with connect(server) as client:
        print("Server:  ", client.server_info.name)
        print("Standard:", client.protocol_version)
        for tool in (await client.list_tools()).tools:
            reads = tool.annotations and tool.annotations.read_only_hint
            print(f"- {tool.name} ({'only reads' if reads else 'can change something'})")
            if "texts" in sys.argv:
                print("   ", tool.description, "\n")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
