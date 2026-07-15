from mcp.server.fastmcp import FastMCP
import os 
mcp = FastMCP("notes-server")

NOTES_DIR = os.path.join(os.path.dirname(__file__), "notes")

@mcp.tool()
def create_note(title:str, content:str)-> str:
    """Create a new note with the title and content."""
    path = os.path.join(NOTES_DIR,f"{title}.md")
    with open(path, "w") as f:
        f.write(content)
    return f"Note '{title} is created"


@mcp.tool()
def read_note(title:str) -> str:
    """Read the note content of the given title."""
    path = os.path.join(NOTES_DIR,f"{title}.md")
    if not os.path.exists(path):
        return f"Note '{title}' not found."
    with open(path, "r") as f:
        content=f.read()
        return f"your note title: {title} is this:\n {content}"
    

@mcp.tool()
def update_note(title:str,new_content:str)->str:
    """Add the new_content to the existing note."""
    path = os.path.join(NOTES_DIR,f"{title}.md")
    if not os.path.exists(path):
        return f"Note '{title}' not found."
    with open(path, "w") as f:
        f.write(new_content)
    return f"{title} note updated"


@mcp.tool()
def delete_note(title:str)->str:
    """delete the note with the given title"""
    path = os.path.join(NOTES_DIR,f"{title}.md")
    if not os.path.exists(path):
        return f"Note '{title}' not found."
    os.remove(path)
    return f"{title} has been removed"


@mcp.tool()
def search_note(title:str)->str:
    """Search for notes with the given title"""
    Match = []
    for filename  in os.listdir(NOTES_DIR):
        if title in filename:
            path = os.path.join(NOTES_DIR,f"{filename}")
            with open(path,"r") as f:
                content = f.read()
            Match.append(f"{filename}:\n {content}")
    if not Match:
        return "No notes found."
    return  "\n\n".join(Match)



if __name__ == "__main__":
    mcp.run()