# k8s_mcp.py: a small read-only Kubernetes MCP server
#   Test it: python mcp_client.py   (or the MCP Inspector, if you have Node.js)
from mcp.server.mcpserver import MCPServer   # mcp 2.x (FastMCP in mcp 1.x)
from kubernetes import client, config

config.load_kube_config()
v1 = client.CoreV1Api()
mcp = MCPServer('k8s-readonly')

@mcp.tool()
def get_pods(namespace: str) -> str:
    """List pods and their status in a namespace. Read-only."""
    pods = v1.list_namespaced_pod(namespace)
    return '\n'.join(f'{p.metadata.name}: {p.status.phase}' for p in pods.items)

@mcp.tool()
def get_events(namespace: str) -> str:
    """Recent events in a namespace, newest last. Read-only."""
    ev = v1.list_namespaced_event(namespace).items[-20:]
    return '\n'.join(f'{e.reason}: {e.message}' for e in ev)

if __name__ == '__main__':
    mcp.run()   # stdio transport
