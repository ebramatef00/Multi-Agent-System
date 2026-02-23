import os
from dotenv import load_dotenv


def load_config():
    load_dotenv()

    use_openrouter = os.environ.get("USE_OPENROUTER", "false").lower() == "true"

    if use_openrouter:
        if not os.environ.get("OPENROUTER_API_KEY"):
            print("Warning: OPENROUTER_API_KEY environment variable is missing.")
        if not os.environ.get("MODEL_NAME"):
            os.environ["MODEL_NAME"] = "openrouter/arcee-ai/trinity-large-preview:free"
    else:
        if not os.environ.get("MODEL_NAME"):
            os.environ["MODEL_NAME"] = "gemini/gemini-2.5-flash"

        if not os.environ.get("GOOGLE_API_KEY"):
            print("Warning: GOOGLE_API_KEY environment variable is missing. LLM agents will fail to run.")


def get_llm():
    from crewai import LLM

    use_openrouter = os.environ.get("USE_OPENROUTER", "false").lower() == "true"
    model_name = os.environ.get("MODEL_NAME")

    if use_openrouter:
        return LLM(model=model_name, api_key=os.environ.get("OPENROUTER_API_KEY"))
    else:
        return LLM(model=model_name, api_key=os.environ.get("GOOGLE_API_KEY"))
