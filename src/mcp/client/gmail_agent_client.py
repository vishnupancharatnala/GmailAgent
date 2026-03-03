from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession
import asyncio


# class GmailAgentMCPClient:

#     def __init__(self):
#         server_params = StdioServerParameters(
#             command="python",
#             args=["-m", "src.mcp.servers.gmail_stdio_server"],
#         )

#         self.client = stdio_client(server_params)

#     def list_tools(self):
#         return self.client.list_tools()

#     def call_tool(self, tool_name, arguments):
#         return self.client.call_tool(tool_name, arguments)




# ## mcp clients must be asyn, and also client manager also asyn and also agent should be async
### but this is a simple project i will only make the client async and the rest will be sync for now, but in future i will make everything async




import asyncio
from typing import Any, Dict, List

from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.client.session import ClientSession
from mcp.types import Tool


class GmailAgentMCPClient:
    """
    MCP Client wrapper for Gmail MCP Server.

    This class hides async MCP communication behind
    synchronous methods so the Agent and ClientManager
    can remain fully synchronous.
    """

    def __init__(self) -> None:
        self.server_params = StdioServerParameters(
            command="python",
            args=["-m", "src.mcp.servers.gmail_stdio_server"],
        )

    async def _list_tools_async(self) -> List[Tool]:
        """
        Internal async method to fetch available tools
        from the Gmail MCP server.
        """
        async with stdio_client(self.server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                result = await session.list_tools()

                # IMPORTANT: Extract tools list
                return result.tools

    async def _call_tool_async(self,tool_name: str,arguments: Dict[str, Any]) -> Any:
        """
        Internal async method to call a tool
        on the Gmail MCP server.
        """
        async with stdio_client(self.server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                result = await session.call_tool(tool_name, arguments)

                # Return structured content safely
                return result.content

    def list_tools(self) -> List[Tool]:
        """
        Public synchronous wrapper for listing tools.
        """
        return asyncio.run(self._list_tools_async())

    def call_tool(self,tool_name: str,arguments: Dict[str, Any]) -> Any:
        """
        Public synchronous wrapper for calling a tool.
        """
        return asyncio.run(self._call_tool_async(tool_name, arguments))