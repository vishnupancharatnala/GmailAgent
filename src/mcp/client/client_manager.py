class MCPClientManager:

    def __init__(self):
        self.clients = []
        self.tool_map = {}

    def register_client(self, client):
        self.clients.append(client)

        tools = client.list_tools()

        for tool in tools:
            self.tool_map[tool.name] = client

    def list_all_tools(self):
        return list(self.tool_map.keys())

    def call_tool(self, tool_name, arguments):

        if tool_name not in self.tool_map:
            raise Exception(f"Tool {tool_name} not found")

        client = self.tool_map[tool_name]
        return client.call_tool(tool_name, arguments)