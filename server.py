from mcp.server.fastmcp import FastMCP
import os 
mcp = FastMCP("notes-server")

NOTES_DIR = "notes"

@mcp.tool()
def create_note(title:str, content:str)-> str:
    """Create a new note with the title and content."""
    path = os.path.join(NOTES_DIR,f"{title}.md")
    with open(path, "w") as f:
        f.write(content)
    return f"Note '{title} is created"