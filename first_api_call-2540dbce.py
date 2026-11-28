"""Week 3: my first API call, with token count and estimated cost.
Usage:
python first_api_call.py            # uses the default provider below
python first_api_call.py gemini     # or: openai, ollama
"""
import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

# One place for provider, model and price settings (prices per 1M tokens)
PROVIDERS = {
    "openai": {
        "key_name": "OPENAI_API_KEY",
        "base_url": None,  # the library's default
        "model": "gpt-6-luna",
        "input_price": 0.10,
        "output_price": 0.50,
    },
    "gemini": {
        "key_name": "GEMINI_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "model": "gemini-3.1-flash-lite",
        "input_price": 0.25,
        "output_price": 1.50,
    },
    "ollama": {
        "key_name": None,  # no real key needed
        "base_url": "http://localhost:11434/v1/",
        "model": "llama3.2",
        "input_price": 0.0,
        "output_price": 0.0,
    },
}
DEFAULT_PROVIDER = "openai"

# My own prompts
SYSTEM_PROMPT = (
    "You are a friendly study coach for first-year computer science students. "
    "Explain things simply, with one everyday example, in under 100 words."
)
USER_PROMPT = "What is the difference between a list and a dictionary in Python?"


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PROVIDER
    if name not in PROVIDERS:
        sys.exit(f"Unknown provider '{name}'. Choose from: {', '.join(PROVIDERS)}")
    cfg = PROVIDERS[name]
    # 1. Load the key from .env (never typed in the code)
    load_dotenv()
    if cfg["key_name"]:
        api_key = os.getenv(cfg["key_name"])
        if not api_key:
            sys.exit(
                f"Missing {cfg['key_name']}. Add it to your .env file "
                "(next to this script) and try again."
            )
    else:
        api_key = "ollama"  # any text works for a local model

    # 2. Create the client
    client = OpenAI(api_key=api_key, base_url=cfg["base_url"])

    # 3. Send one chat-completion request
    try:
        response = client.chat.completions.create(
            model=cfg["model"],
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": USER_PROMPT},
            ],
        )
    except Exception as e:
        sys.exit(f"API call failed: {e}")

    # 4. Print the answer
    print("Answer:")
    print(response.choices[0].message.content)
    print()

    # 5. Token counts and cost
    usage = response.usage
    if usage is None:
        sys.exit("This model did not return token counts. Try another model.")

    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens
    cost = (
        input_tokens * cfg["input_price"] + output_tokens * cfg["output_price"]
    ) / 1_000_000

    print(f"Model: {cfg['model']}")
    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Total tokens: {total_tokens}")
    print(f"Estimated cost: ${cost:.6f} (about ${cost * 1000:.2f} per 1,000 calls)")


if __name__ == "__main__":
    main()
