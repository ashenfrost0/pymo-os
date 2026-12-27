"""
═══════════════════════════════════════════════════════════════════
PYMO OS - Configuration Module
═══════════════════════════════════════════════════════════════════

This module loads all environment variables and settings from .env file.
It's the central place for all configuration.

Usage:
    from config import config
    model = config.DEFAULT_LOCAL_MODEL
    timeout = config.RESPONSE_TIMEOUT
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file from project root
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

class Config:
    """Configuration class - loads settings from environment variables"""
    
    # ─────────────────────────────────────────────────────
    # LOCAL AI SETTINGS
    # ─────────────────────────────────────────────────────
    
    # Ollama server address
    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    
    # Default model to use
    DEFAULT_LOCAL_MODEL = os.getenv("DEFAULT_LOCAL_MODEL", "llama2")
    
    # Available local models
    LOCAL_MODELS = os.getenv("LOCAL_MODELS", "llama2 mistral phi-3").split()
    
    # ─────────────────────────────────────────────────────
    # PYMO PERSONALITY
    # ─────────────────────────────────────────────────────
    
    # What PYMO calls the user
    USER_NAME = os.getenv("USER_NAME", "Boss")
    
    # PYMO's name
    PYMO_NAME = os.getenv("PYMO_NAME", "PYMO")
    
    # Voice type
    PERSONALITY_VOICE = os.getenv("PERSONALITY_VOICE", "female")
    
    # Personality description
    PERSONALITY_DESCRIPTION = os.getenv(
        "PERSONALITY_DESCRIPTION",
        "intelligent, calm, helpful, opinionated AI assistant inspired by JARVIS and FRIDAY"
    )
    
    # ─────────────────────────────────────────────────────
    # CLOUD AI SETTINGS (For Phase 8+)
    # ─────────────────────────────────────────────────────
    
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY", "")
    
    # ─────────────────────────────────────────────────────
    # SYSTEM SETTINGS
    # ─────────────────────────────────────────────────────
    
    # Debug mode
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # Log level
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Response timeout
    RESPONSE_TIMEOUT = int(os.getenv("RESPONSE_TIMEOUT", "60"))
    
    # Max tokens
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1000"))
    
    # ─────────────────────────────────────────────────────
    # SPEECH SETTINGS (Phase 3+)
    # ─────────────────────────────────────────────────────
    
    WAKE_WORD = os.getenv("WAKE_WORD", "Hey PYMO")
    MICROPHONE_DEVICE = int(os.getenv("MICROPHONE_DEVICE", "0"))
    WHISPER_MODEL_SIZE = os.getenv("WHISPER_MODEL_SIZE", "base")
    TTS_VOICE = os.getenv("TTS_VOICE", "female")
    SPEECH_LANGUAGE = os.getenv("SPEECH_LANGUAGE", "en")
    
    # ─────────────────────────────────────────────────────
    # DATABASE (Phase 7+)
    # ─────────────────────────────────────────────────────
    
    DATABASE_PATH = os.getenv("DATABASE_PATH", "data/pymo.db")
    SEMANTIC_SEARCH = os.getenv("SEMANTIC_SEARCH", "False").lower() == "true"
    
    # ─────────────────────────────────────────────────────
    # AUTOMATION & SECURITY
    # ─────────────────────────────────────────────────────
    
    SAFETY_MODE = os.getenv("SAFETY_MODE", "True").lower() == "true"
    AUTO_EXECUTE = os.getenv("AUTO_EXECUTE", "False").lower() == "true"
    
    # ─────────────────────────────────────────────────────
    # REMOTE CONTROL (Phase 11+)
    # ─────────────────────────────────────────────────────
    
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
    REMOTE_PORT = int(os.getenv("REMOTE_PORT", "8000"))
    
    @classmethod
    def validate(cls):
        """Validate that all required settings are present"""
        required = ["OLLAMA_HOST"]
        missing = [key for key in required if not getattr(cls, key, None)]
        
        if missing:
            raise ValueError(f"Missing required config: {missing}")
        
        return True
    
    @classmethod
    def print_config(cls):
        """Print current configuration (for debugging)"""
        print("\n" + "="*60)
        print("PYMO OS - CURRENT CONFIGURATION")
        print("="*60)
        print(f"Ollama Host: {cls.OLLAMA_HOST}")
        print(f"Default Model: {cls.DEFAULT_LOCAL_MODEL}")
        print(f"Local Models: {', '.join(cls.LOCAL_MODELS)}")
        print(f"User Name: {cls.USER_NAME}")
        print(f"Debug Mode: {cls.DEBUG}")
        print(f"Safety Mode: {cls.SAFETY_MODE}")
        print("="*60 + "\n")

# Create a global config instance
config = Config()

# Validate on import
try:
    config.validate()
except ValueError as e:
    print(f"⚠️ WARNING: {e}")
    print("Make sure .env file exists and OLLAMA_HOST is set")

if __name__ == "__main__":
    # Print config when run directly
    config.print_config()
