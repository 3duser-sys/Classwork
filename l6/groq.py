import config
from openai import OpenAI

GROQ_URL = "https://api.openai.com/v1/groq"
MODELS = getattr(config, "GROQ_MODELS", ["openai/gpt-oss-20b", "openai/gpt-oss/120b", "qwen/qwen3.8-27b", "allam-2-7b"])

def generate_response(prompt: str, temperature: float = 0.3, max_tokens: int = 512) -> str:
    key = getattr(config, "GROQ_API_KEY", None)
    if not key:
        return "GROQ_API_KEY is not set in config.py"
    c = OpenAI(api_key=key, base_url=GROQ_URL)
    last_err = None
    for m in MODELS:
        try:
            extra = {"reasoning_effort": "low"} if "gpt-oss" in m else {}
            r = c.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
                **extra,
            )
            text = r.choices[0].message.content
            if text and text.strip():
                return text
            last_err = Exception(f"{m} gave an empty answer") 
        except Exception as e:
            last_err = e

    return (
        "Groq models are currently unavailable. Please check your API key and try again later." \
        f"Tried models: {', '.join(MODELS)}. Last error: {last_err}"
        "FIX:\n"
        "1. Ensure your GROQ_API_KEY is set correctly in config.py.\n"
        "2. Switch to hf by importing hf.py and using HF_API_KEY instead.\n"
        f"Details: {last_err}"
        f"\n If errors persist, check if any providers are down/"
    )
