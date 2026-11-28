# ITI Assignment Week 3: First API Call

A small Python script that sends one chat-completion request through OpenAI-compatible APIs, then prints the response, token usage, and estimated cost.

## Setup

1. Create and activate a Python virtual environment if desired.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add the key for the provider you plan to use. Keep `.env` private and do not commit API keys.

## Run

```bash
python first_api_call.py            # default provider: openai
python first_api_call.py gemini
python first_api_call.py ollama
```

Ollama must be running locally at the configured endpoint. Model names and price estimates are defined in `first_api_call.py`.
