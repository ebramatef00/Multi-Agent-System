import pytest
import sys
import os
from dotenv import load_dotenv

# Add src to the Python path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# Load environment variables so MODEL_NAME etc. are set before agents are created
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# Trigger config load to set defaults
from config import load_config
load_config()

from crewai import Agent, Task
from agents import get_research_agent, get_analyst_agent, get_writer_agent, get_editor_agent

def test_research_agent_creation():
    agent = get_research_agent()
    assert isinstance(agent, Agent)
    assert agent.role == "Senior Research Analyst"
    assert len(agent.tools) == 2  # WebSearch and WebScraper

def test_analyst_agent_creation():
    agent = get_analyst_agent()
    assert isinstance(agent, Agent)
    assert agent.role == "Data Analyst & Strategist"
    assert len(agent.tools) == 0  # Pure reasoning

def test_writer_agent_creation():
    agent = get_writer_agent()
    assert isinstance(agent, Agent)
    assert agent.role == "Senior Content Writer"
    assert len(agent.tools) == 1  # FileWriter

def test_editor_agent_creation():
    agent = get_editor_agent()
    assert isinstance(agent, Agent)
    assert agent.role == "Chief Editor & Quality Reviewer"
    assert len(agent.tools) == 1  # QualityChecker
