import pytest
import sys
import os

# Add src to the Python path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tools.web_search import WebSearchTool
from tools.web_scraper import WebScraperTool
from tools.file_writer import FileWriterTool
from tools.quality_checker import QualityCheckerTool

def test_web_search_tool():
    tool = WebSearchTool()
    result = tool._run("Artificial Intelligence")
    assert "Result 1" in result
    assert "Title:" in result
    assert "URL:" in result

def test_web_scraper_tool():
    tool = WebScraperTool()
    # Assuming wikipedia is generally accessible and has some content
    result = tool._run("https://en.wikipedia.org/wiki/Artificial_intelligence")
    assert len(result) > 0
    assert "Artificial" in result or "intelligence" in result.lower()

def test_file_writer_tool(tmp_path):
    # Temporarily change current working dir to tmp_path to test file output
    original_cwd = os.getcwd()
    os.chdir(tmp_path)
    
    try:
        tool = FileWriterTool()
        result = tool._run("test_output.md", "# Hello World")
        
        assert "Successfully saved" in result
        filepath = os.path.join(tmp_path, "output", "test_output.md")
        assert os.path.exists(filepath)
        
        with open(filepath, "r") as f:
            content = f.read()
            assert content == "# Hello World"
    finally:
        os.chdir(original_cwd)

def test_quality_checker_tool():
    tool = QualityCheckerTool()
    
    # Test with good content
    good_content = """# Great Article
## Introduction
This is a comprehensive article with enough words to pass the basic checks, though it might still be short.
We need some more words to make it look realistic.
[Source](http://example.com)

## Conclusion
To conclude, this is good.
"""
    result = tool._run(good_content)
    assert "Word Count" in result
    assert "Readability Score" in result
    assert "Main Title (H1) Present:** Yes" in result
    assert "H2 Sections:** 2" in result

    # Test with empty content
    empty_result = tool._run("")
    assert "Error: Content is empty" in empty_result
