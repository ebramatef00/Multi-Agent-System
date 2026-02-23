import re
import textstat
from crewai.tools import BaseTool


class QualityCheckerTool(BaseTool):
    name: str = "Quality Checker Tool"
    description: str = (
        "A tool that checks the quality of a drafted article by analyzing word count, "
        "readability score, and the presence of basic structural elements like headers."
    )

    def _run(self, content: str) -> str:
        if not content or len(content.strip()) == 0:
            return "Error: Content is empty."

        word_count = len(content.split())

        try:
            readability_score = textstat.flesch_reading_ease(content)
            readability_grade = textstat.text_standard(content)
        except Exception:
            readability_score = "N/A"
            readability_grade = "N/A"

        has_h1 = bool(re.search(r"^#\s+.+", content, re.MULTILINE))
        h2_count = len(re.findall(r"^##\s+.+", content, re.MULTILINE))
        h3_count = len(re.findall(r"^###\s+.+", content, re.MULTILINE))
        link_count = len(re.findall(r"\[.+\]\(.+\)", content))

        report = [
            "### Quality Check Report",
            f"- **Word Count:** {word_count}",
            f"- **Readability Score (Flesch):** {readability_score} (Grade level: {readability_grade})",
            f"- **Main Title (H1) Present:** {'Yes' if has_h1 else 'No'}",
            f"- **H2 Sections:** {h2_count}",
            f"- **H3 Subsections:** {h3_count}",
            f"- **Links/Sources Included:** {link_count}",
            "",
            "### Recommendations:",
        ]

        if word_count < 500:
            report.append("- ⚠️ The article is quite short. Consider expanding on key points.")
        elif word_count > 2000:
            report.append("- ⚠️ The article is very long. Ensure it's concise and tightly edited.")

        if h2_count < 2:
            report.append("- ⚠️ Lacks sufficient structure. Break content into more H2 sections.")

        if link_count == 0:
            report.append("- ⚠️ No sources or links detected. Please cite your research.")

        if len(report) == 9:
            report.append("- ✅ Excellent structure and formatting. No major issues detected.")

        return "\n".join(report)
