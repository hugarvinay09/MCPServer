import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    # Configure how to launch the MCP server
    server = StdioServerParameters(
        command="python",
        args=["server/server.py"],
    )

    # Start the server and connect via stdio
    async with stdio_client(server) as (read_stream, write_stream):

        # Create a client session
        async with ClientSession(read_stream, write_stream) as session:

            # Initialize the MCP connection
            await session.initialize()

            print("=" * 50)
            print("Connected to MCP Server")
            print("=" * 50)

            # List available tools
            tools = await session.list_tools()

            print("\nAvailable Tools\n")

            for tool in tools.tools:
                print(f"Tool Name : {tool.name}")
                print(f"Description : {tool.description}")
                print("-" * 40)

            # Call add()
            result = await session.call_tool(
                "add",
                arguments={
                    "a": 10,
                    "b": 20,
                },
            )

            print("\nResult of add(10,20):")
            print(result.content)

            # Call multiply()
            result = await session.call_tool(
                "multiply",
                arguments={
                    "a": 5,
                    "b": 6,
                },
            )

            print("\nResult of multiply(5,6):")
            print(result.content)


if __name__ == "__main__":
    asyncio.run(main())