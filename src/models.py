from pydantic import BaseModel, HttpUrl, Field
from typing import List, Optional

class ResearchFinding(BaseModel):
    title: str = Field(description="The title or brief summary of the specific finding")
    source_url: str = Field(description="The URL or source where the information was found")
    summary: str = Field(description="A detailed description or excerpt of the finding")
    relevance_score: float = Field(default=0.0, description="Relevance score from 0.0 to 1.0")

class ResearchReport(BaseModel):
    topic: str = Field(description="The main topic that was researched")
    findings: List[ResearchFinding] = Field(description="A list of relevant findings gathered during research")
    raw_notes: str = Field(description="Any additional raw notes or context gathered during research")

class AnalysisReport(BaseModel):
    key_themes: List[str] = Field(description="The primary themes identified from the raw research")
    key_data_points: List[str] = Field(description="Important statistics, quotes, or facts to include in the article")
    summary: str = Field(description="An overarching summary of the analysis")
    recommended_angle: str = Field(description="The recommended narrative or structural angle for the final article")

class ArticleDraft(BaseModel):
    title: str = Field(description="The title of the drafted article")
    content: str = Field(description="The complete body of the article formatted in Markdown")
    word_count: int = Field(description="The total word count of the computed article")
    sources: List[str] = Field(description="A list of source URLs or references used in the article")

class EditorialReview(BaseModel):
    overall_score: int = Field(description="The overall quality score of the draft from 1 to 10")
    strengths: List[str] = Field(description="Key strengths identified in the article draft")
    improvements: List[str] = Field(description="Areas or suggestions for improving the draft")
    final_verdict: str = Field(description="The final decision: 'publish', 'revise', or 'reject'")
