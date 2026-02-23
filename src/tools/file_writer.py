import os
import re
from crewai.tools import BaseTool


class FileWriterTool(BaseTool):
    name: str = "File Writer Tool"
    description: str = (
        "A tool that can be used to write an article draft to a Markdown file. "
        "It takes a filename and content, and saves it to the output directory."
    )

    def _run(self, filename: str, content: str) -> str:
        clean_filename = re.sub(r"[^\w\-_\. ]", "_", filename)
        if not clean_filename.endswith(".md"):
            clean_filename += ".md"

        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

        filepath = os.path.join(output_dir, clean_filename)

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            return f"Successfully saved article to {filepath}"
        except Exception as e:
            return f"Error saving file {filepath}: {str(e)}"
