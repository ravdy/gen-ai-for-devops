# mcp_client.py: connect to the MCP server, list its tools, and call one
#   python mcp_client.py demo
import asyncio, os, sys
from mcp import Client, StdioServerParameters

async def main(namespace):
    server = StdioServerParameters(command=sys.executable, args=['k8s_mcp.py'],
                                    env=dict(os.environ))   # pass KUBECONFIG through to the server
    async with Client(server) as client:
        tools = await client.list_tools()
        print('Tools on the server:')
        for t in tools.tools:
            print(f'  {t.name}: {t.description}')
        result = await client.call_tool('get_pods', {'namespace': namespace})
        print(f'\nget_pods({namespace}):')
        print(result.content[0].text)

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'demo'))
