import logging

REQUIRED = ["client_name", "industry", "problem", "objectives", "areas"]

def get_logger():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    return logging.getLogger("consulting")

def validate(inputs):
    return [f"{k.replace('_', ' ').title()} is required" for k in REQUIRED
            if not str(inputs.get(k, "")).strip()]

def friendly_error(e):
    text = f"{type(e).__name__} {e}".lower()
    for words, message in [
        (("missing api key",), "Missing API key. Add OPENROUTER_API_KEY to .env."),
        (("401", "authentication"), "Invalid API key. Check it on openrouter.ai."),
        (("429", "ratelimit", "rate limit"), "Rate limit exceeded. Wait, or change the model in crew.jsonc."),
        (("404", "notfound", "no endpoints", "unavailable"), "Model unavailable. Change llm.model in crew.jsonc."),
        (("connection", "timeout", "network"), "Network failure. Check your connection and retry."),
    ]:
        if any(w in text for w in words):
            return message
    return f"Run failed ({type(e).__name__}). Check the configuration files."
