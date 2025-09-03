import os
import json
from crewai.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbclient import NotebookClient


class MyCustomToolInput(BaseModel):
    """Input schema for MyCustomTool."""
    argument: str = Field(..., description="Description of the argument.")

class MyCustomTool(BaseTool):
    name: str = "Name of my tool"
    description: str = (
        "Clear description for what this tool is useful for, your agent will need this information to use it."
    )
    args_schema: Type[BaseModel] = MyCustomToolInput

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "this is an example of a tool output, ignore it and move along."

class CreateNotebookInput(BaseModel):
    spec_json: str = Field(..., description="JSON string specifying notebook title, outfile, and cells.")


class CreateNotebookTool(BaseTool):
    name: str = "create_notebook"
    description: str = (
    "Create a Jupyter notebook from a JSON spec with title, outfile, and cells."
    )
    args_schema: Type[BaseModel] = CreateNotebookInput


    def _run(self, spec_json: str) -> str:
        try:
            spec = json.loads(spec_json)
            title = spec.get("title", "Notebook")
            outfile = spec.get("outfile", f"{title.replace(' ', '_').lower()}.ipynb")
            cells = spec.get("cells", [])

            nb = new_notebook()
            assembled_cells = []
            # Title cell
            assembled_cells.append(new_markdown_cell(f"# {title}"))

            for c in cells:
                ctype = c.get("type", "markdown").lower()
                content = c.get("content", "")
                if ctype == "code":
                    assembled_cells.append(new_code_cell(content))
                else:
                    assembled_cells.append(new_markdown_cell(content))

            nb["cells"] = assembled_cells

            out_path = os.path.join('output', outfile)
            with open(out_path, "w", encoding="utf-8") as f:
                nbformat.write(nb, f)

            return os.path.abspath(out_path)
        except Exception as e:
            return f"ERROR: {e}"


class RunNotebookInput(BaseModel):
    path: str = Field(..., description="Path to the .ipynb file to execute.")
    timeout: int = Field(600, description="Per-cell timeout in seconds.")
    kernel_name: Optional[str] = Field(None, description="Optional Jupyter kernel name.")


class RunNotebookTool(BaseTool):
    name: str = "run_notebook"
    description: str = "Execute a Jupyter notebook in-place and save outputs."
    args_schema: Type[BaseModel] = RunNotebookInput


    def _run(self, path: str, timeout: int = 600, kernel_name: Optional[str] = None) -> str:
        try:
            with open(path, "r", encoding="utf-8") as f:
                nb = nbformat.read(f, as_version=4)

                client = NotebookClient(nb, timeout=timeout, kernel_name=kernel_name)
                client.execute()


            with open(path, "w", encoding="utf-8") as f:
                nbformat.write(nb, f)


            return os.path.abspath(path)
        except Exception as e:
            return f"ERROR: {e}"