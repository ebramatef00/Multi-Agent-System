import os
from dotenv import load_dotenv


class ConfigurationError(Exception):
    pass


def load_config(validate: bool = True):
    load_dotenv()

    use_openrouter = os.environ.get("USE_OPENROUTER", "false").lower() == "true"

    if use_openrouter:
        if not os.environ.get("OPENROUTER_API_KEY"):
            if validate:
                raise ConfigurationError(
                    "OPENROUTER_API_KEY environment variable is required when USE_OPENROUTER=true. "
                    "Please set it in your .env file or environment."
                )
            else:
                print("Warning: OPENROUTER_API_KEY environment variable is missing.")
        if not os.environ.get("MODEL_NAME"):
            os.environ["MODEL_NAME"] = "openrouter/arcee-ai/trinity-large-preview:free"
    else:
        if not os.environ.get("MODEL_NAME"):
            os.environ["MODEL_NAME"] = "gemini/gemini-2.5-flash"

        if not os.environ.get("GOOGLE_API_KEY"):
            if validate:
                raise ConfigurationError(
                    "GOOGLE_API_KEY environment variable is required. "
                    "Please set it in your .env file or environment. "
                    "See README.md for setup instructions."
                )
            else:
                print("Warning: GOOGLE_API_KEY environment variable is missing. LLM agents will fail to run.")


def get_llm():
    from crewai import LLM

    use_openrouter = os.environ.get("USE_OPENROUTER", "false").lower() == "true"
    model_name = os.environ.get("MODEL_NAME")

    if use_openrouter:
        api_key = os.environ.get("OPENROUTER_API_KEY")
        if not api_key:
            raise ConfigurationError("OPENROUTER_API_KEY is not set")
        return LLM(model=model_name, api_key=api_key)
    else:
        api_key = os.environ.get("GOOGLE_API_KEY")
        if not api_key:
            raise ConfigurationError("GOOGLE_API_KEY is not set")
        return LLM(model=model_name, api_key=api_key)
