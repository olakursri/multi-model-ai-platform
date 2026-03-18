# config/settings.py

import os

# Model API Keys (use environment variables in real setup)
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "your-claude-key")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-key")

# Model Routing Configuration
MODEL_ROUTING = {
    "coding": "claude",
    "analysis": "gemini",
    "general": "gemini"
}

# Default parameters
DEFAULT_MAX_TOKENS = 512
DEFAULT_TEMPERATURE = 0.7