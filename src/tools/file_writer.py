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
        safe_filename = os.path.basename(filename)
        
        if safe_filename.lower().endswith(".md"):
            safe_filename = safe_filename[:-3]
        
        clean_filename = re.sub(r"[^\w\-_ ]", "_", safe_filename)
        
        clean_filename = clean_filename.strip(". ")
        
        if not clean_filename:
            clean_filename = "untitled"
        
        clean_filename += ".md"

        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

        filepath = os.path.join(output_dir, clean_filename)
        
        real_output_dir = os.path.realpath(output_dir)
        real_filepath = os.path.realpath(filepath)
        if not real_filepath.startswith(real_output_dir):
            return f"Security error: Invalid file path detected."

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            return f"Successfully saved article to {filepath}"
        except IOError as e:
            return f"Error saving file {filepath}: {str(e)}"
        except Exception as e:
            return f"Unexpected error saving file: {str(e)}"
