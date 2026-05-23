"""Application configuration.

All secrets and tunable settings are read from environment variables, so no
credentials ever live in source control. Copy `.env.example` to `.env` and fill
in your keys, or export the variables in your shell before launching the app.
"""

import os

try:
    # Optional: load variables from a local .env file if python-dotenv is installed.
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # pragma: no cover - dotenv is optional
    pass


class Config:
    # --- AI providers -----------------------------------------------------
    # OpenAI key. Vocareum-issued keys (prefixed "voc-") are also supported and
    # are automatically routed through the Vocareum endpoint by the agents.
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_openai_api_key_here")

    # Optional alternative provider.
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "your_anthropic_api_key_here")

    # --- Optional financial / news data APIs ------------------------------
    ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY", "your_alpha_vantage_key_here")
    QUANDL_API_KEY = os.getenv("QUANDL_API_KEY", "your_quandl_key_here")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "your_tavily_key_here")

    # --- Database ---------------------------------------------------------
    # The app falls back to CSV storage if no database is reachable.
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/trading_db")

    # --- Application settings --------------------------------------------
    DEFAULT_SYMBOL = os.getenv("DEFAULT_SYMBOL", "AAPL")
    CACHE_TIMEOUT_HOURS = int(os.getenv("CACHE_TIMEOUT_HOURS", "12"))

    # --- AI model settings ------------------------------------------------
    DEFAULT_AI_MODEL = os.getenv("DEFAULT_AI_MODEL", "gpt-4o")
    USE_OPENAI = os.getenv("USE_OPENAI", "True").strip().lower() in ("1", "true", "yes")
