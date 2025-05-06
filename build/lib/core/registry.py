class Registry:
    def __init__(self):
        self.agents = {}
        self.tools = {}

    def register_agent(self, agent):
        self.agents[agent.name] = agent

    def register_tool(self, tool):
        self.tools[tool.name] = tool

    def get_agent(self, name):
        return self.agents.get(name)

    def get_tool(self, name):
        return self.tools.get(name)
