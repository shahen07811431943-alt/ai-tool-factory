from pathlib import Path
import re
import os
from mcp.server.fastmcp import FastMCP

ROOT = Path(os.getenv("WORKSPACE_ROOT", "./workspace")).resolve()
ROOT.mkdir(parents=True, exist_ok=True)

mcp = FastMCP("AI Tool Factory")

def safe_project_path(project_name: str) -> Path:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", project_name):
        raise ValueError("Invalid project name")
    path = (ROOT / project_name).resolve()
    if ROOT not in path.parents:
        raise ValueError("Path escapes workspace")
    return path

@mcp.tool()
def create_project(project_name: str, description: str) -> dict:
    """Create a new project directory and a starter README."""
    path = safe_project_path(project_name)
    path.mkdir(parents=True, exist_ok=False)
    (path / "README.md").write_text(
        f"# {project_name}\n\n{description.strip()}\n",
        encoding="utf-8",
    )
    return {"created": True, "project": project_name, "path": str(path)}

@mcp.tool()
def write_project_file(project_name: str, relative_path: str, content: str) -> dict:
    """Write a text file inside an existing project workspace."""
    project = safe_project_path(project_name)
    if not project.is_dir():
        raise FileNotFoundError("Project does not exist")
    rel = Path(relative_path)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Invalid relative path")
    target = (project / rel).resolve()
    if project not in target.parents:
        raise ValueError("Path escapes project")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return {"written": True, "project": project_name, "file": str(rel)}

@mcp.tool()
def list_project_files(project_name: str) -> list[str]:
    """List files in a project without executing them."""
    project = safe_project_path(project_name)
    if not project.is_dir():
        raise FileNotFoundError("Project does not exist")
    return sorted(str(p.relative_to(project)) for p in project.rglob("*") if p.is_file())

if __name__ == "__main__":
    mcp.run()
