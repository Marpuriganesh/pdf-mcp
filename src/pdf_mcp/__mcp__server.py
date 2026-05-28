from mcp.server.fastmcp import FastMCP
from .tools import register_document_tools, register_page_tools

mcp = FastMCP("pdf-mcp", port=9000)

register_document_tools(mcp=mcp)
register_page_tools(mcp=mcp)


def mcp_run():
    mcp.run(transport="streamable-http")
