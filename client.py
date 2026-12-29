import os
import openai
from dotenv import load_dotenv
from openai import OpenAI

MODEL = "openrouter/free"
MAX_TOKENS = 1500

def create_client():
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("API_KEY")

    if not api_key:
        print("Error: API key is missing. Add OPENROUTER_API_KEY to your .env file.")
        raise SystemExit(1)

    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

def ask_api(client, messages, use_limit):
    parametres = {"model": MODEL, "messages": messages}
    if use_limit:
        parametres["max_tokens"] = MAX_TOKENS

    try:
        response = client.chat.completions.create(**parametres)
        return response, use_limit
    except openai.AuthenticationError:
        print("Error: invalid API key. Check your .env file.")
    except openai.RateLimitError:
        print("Error: too many requests. Wait a moment and try again.")
    except openai.APIConnectionError:
        print("Error: cannot reach the server. Check your internet connection.")
    except openai.BadRequestError:
        print("Error: the request was refused. Length limit disabled, please ask again.")
        return None, False
    except Exception as error:
        print("Unexpected error:", error)

    return None, use_limit