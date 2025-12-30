# AI Demo with OpenRouter

A simple Python script demonstrating how to call AI through code using OpenRouter API.

## Setup

1. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install requests python-dotenv
   ```

2. Create a `.env` file with your API key:
   ```
   API_KEY=your-openrouter-api-key
   ```

3. Get your API key from https://openrouter.ai/keys

## Usage

```bash
source venv/bin/activate
python ai_demo.py
```

## How it works

The script sends a request to OpenRouter's API with:
- **Headers**: Authentication and content type
- **Body**: Model name and user message
- **Response**: JSON containing the AI's answer
