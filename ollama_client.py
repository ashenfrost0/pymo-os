"""
═══════════════════════════════════════════════════════════════════
PYMO OS - Ollama Client
═══════════════════════════════════════════════════════════════════

This module provides the interface to Ollama, the local LLM runtime.

What Ollama does:
- Runs AI models locally (no internet needed)
- Supports multiple models (Llama2, Mistral, Phi-3, etc.)
- Fast local inference
- Complete privacy (data stays on your computer)

Ollama must be installed: https://ollama.ai/
Models must be downloaded: ollama pull llama2
"""

import requests
import logging
import time
from typing import Optional, Dict, List
from config import config

# Setup logging
logger = logging.getLogger(__name__)


class OllamaClient:
    """
    Client for interacting with Ollama local LLM server.
    
    Usage:
        client = OllamaClient()
        response = client.generate("What is AI?")
        print(response)
    """
    
    def __init__(self, host: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize Ollama client.
        
        Args:
            host: Ollama server URL (default from config)
            model: Model to use (default from config)
        """
        self.host = host or config.OLLAMA_HOST
        self.model = model or config.DEFAULT_LOCAL_MODEL
        self.timeout = config.RESPONSE_TIMEOUT
        
        logger.debug(f"Initializing OllamaClient")
        logger.debug(f"  Host: {self.host}")
        logger.debug(f"  Model: {self.model}")
    
    def is_available(self) -> bool:
        """
        Check if Ollama server is running and responsive.
        
        Returns:
            True if Ollama is available, False otherwise
        """
        try:
            response = requests.get(
                f"{self.host}/api/tags",
                timeout=5
            )
            return response.status_code == 200
        except Exception as e:
            logger.warning(f"Ollama not available: {e}")
            return False
    
    def list_models(self) -> List[str]:
        """
        Get list of available models.
        
        Returns:
            List of model names available on this Ollama instance
        """
        try:
            response = requests.get(
                f"{self.host}/api/tags",
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                models = [m["name"].split(":")[0] for m in data.get("models", [])]
                return models
            else:
                logger.error(f"Failed to get models: {response.status_code}")
                return []
        except Exception as e:
            logger.error(f"Error listing models: {e}")
            return []
    
    def is_model_available(self, model: Optional[str] = None) -> bool:
        """
        Check if a specific model is available.
        
        Args:
            model: Model name to check (default to self.model)
            
        Returns:
            True if model is available, False otherwise
        """
        model = model or self.model
        available_models = self.list_models()
        return model in available_models
    
    def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> str:
        """
        Generate response from Ollama model.
        
        Args:
            prompt: Input prompt
            model: Model to use (default: self.model)
            system_prompt: System context for the model
            temperature: Creativity (0.0-1.0, higher = more creative)
            max_tokens: Maximum response length
            stream: If True, return generator for streaming response
            
        Returns:
            Generated text response (or generator if stream=True)
            
        Example:
            response = client.generate("What is Python?")
            print(response)
        """
        model = model or self.model
        max_tokens = max_tokens or config.MAX_TOKENS
        
        # Build the request
        request_data = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        # Add system prompt if provided
        if system_prompt:
            request_data["system"] = system_prompt
        
        try:
            logger.debug(f"Requesting generation from {model}")
            logger.debug(f"Prompt: {prompt[:100]}...")
            
            response = requests.post(
                f"{self.host}/api/generate",
                json=request_data,
                timeout=self.timeout,
                stream=stream
            )
            
            if response.status_code != 200:
                error_msg = f"Ollama error {response.status_code}: {response.text}"
                logger.error(error_msg)
                return f"❌ Error: {error_msg}"
            
            # Handle streaming response
            if stream:
                def response_generator():
                    for chunk in response.iter_lines():
                        if chunk:
                            try:
                                import json
                                data = json.loads(chunk)
                                if "response" in data:
                                    yield data["response"]
                            except:
                                pass
                return response_generator()
            
            # Handle non-streaming response
            data = response.json()
            generated_text = data.get("response", "")
            
            logger.debug(f"Generation complete")
            logger.debug(f"Response length: {len(generated_text)} chars")
            
            return generated_text
        
        except requests.exceptions.Timeout:
            error_msg = f"Ollama request timed out (timeout={self.timeout}s). Model may be slow."
            logger.error(error_msg)
            return f"❌ {error_msg}"
        
        except requests.exceptions.ConnectionError:
            error_msg = "Cannot connect to Ollama. Is it running? Run: ollama serve"
            logger.error(error_msg)
            return f"❌ {error_msg}"
        
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            return f"❌ {error_msg}"
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Chat interface (message-based conversation).
        
        Args:
            messages: List of {"role": "user"/"assistant", "content": "text"}
            model: Model to use (default: self.model)
            temperature: Creativity level
            max_tokens: Max response length
            
        Returns:
            Assistant's response
            
        Example:
            messages = [
                {"role": "user", "content": "What is Python?"},
                {"role": "assistant", "content": "Python is..."},
                {"role": "user", "content": "How do I learn it?"}
            ]
            response = client.chat(messages)
        """
        model = model or self.model
        max_tokens = max_tokens or config.MAX_TOKENS
        
        request_data = {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        try:
            logger.debug(f"Chat request to {model}")
            
            response = requests.post(
                f"{self.host}/api/chat",
                json=request_data,
                timeout=self.timeout
            )
            
            if response.status_code != 200:
                return f"❌ Error: {response.status_code}"
            
            data = response.json()
            return data.get("message", {}).get("content", "")
        
        except Exception as e:
            logger.error(f"Chat error: {e}")
            return f"❌ Error: {str(e)}"
    
    def pull_model(self, model_name: str) -> bool:
        """
        Download a model from Ollama registry.
        
        Note: This is a blocking operation. It can take minutes.
        
        Args:
            model_name: Name of model (e.g., "llama2", "mistral")
            
        Returns:
            True if successful, False otherwise
            
        Example:
            client.pull_model("mistral")
            # This downloads the Mistral model (~5GB)
        """
        try:
            logger.info(f"Starting download of {model_name}...")
            
            response = requests.post(
                f"{self.host}/api/pull",
                json={"name": model_name},
                timeout=None,  # No timeout for downloads
                stream=True
            )
            
            if response.status_code != 200:
                logger.error(f"Failed to pull model: {response.status_code}")
                return False
            
            # Stream the download progress
            for line in response.iter_lines():
                if line:
                    import json
                    try:
                        data = json.loads(line)
                        if "status" in data:
                            print(f"  {data['status']}")
                    except:
                        pass
            
            logger.info(f"✅ Successfully downloaded {model_name}")
            return True
        
        except Exception as e:
            logger.error(f"Error pulling model: {e}")
            return False
    
    def get_model_info(self, model: Optional[str] = None) -> Dict:
        """
        Get detailed information about a model.
        
        Args:
            model: Model name (default: self.model)
            
        Returns:
            Dictionary with model info
        """
        model = model or self.model
        
        try:
            response = requests.post(
                f"{self.host}/api/show",
                json={"name": model},
                timeout=5
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"error": f"Status {response.status_code}"}
        
        except Exception as e:
            return {"error": str(e)}
    
    def set_model(self, model: str):
        """
        Set the default model for this client.
        
        Args:
            model: Model name to use
        """
        self.model = model
        logger.info(f"Model changed to: {model}")


# Convenience functions
def quick_generate(prompt: str, model: Optional[str] = None) -> str:
    """
    Quick one-off generation without creating a client.
    
    Args:
        prompt: Input prompt
        model: Model to use (default from config)
        
    Returns:
        Generated response
        
    Example:
        response = quick_generate("What is AI?")
    """
    client = OllamaClient(model=model)
    return client.generate(prompt)


def quick_chat(prompt: str, model: Optional[str] = None) -> str:
    """
    Quick one-off chat without creating a client.
    
    Args:
        prompt: User message
        model: Model to use (default from config)
        
    Returns:
        Assistant response
    """
    client = OllamaClient(model=model)
    messages = [{"role": "user", "content": prompt}]
    return client.chat(messages)


if __name__ == "__main__":
    # Test the client
    print("\n" + "="*60)
    print("OLLAMA CLIENT TEST")
    print("="*60)
    
    client = OllamaClient()
    
    # Check if available
    if client.is_available():
        print("✅ Ollama is running")
    else:
        print("❌ Ollama is not running")
        print("Start Ollama: ollama serve")
        exit(1)
    
    # List models
    print("\nAvailable models:")
    models = client.list_models()
    for model in models:
        print(f"  - {model}")
    
    # Test generation
    if client.is_model_available():
        print(f"\n🤖 Testing {client.model}...")
        response = client.generate("What is artificial intelligence?")
        print(f"Response: {response[:200]}...")
    else:
        print(f"\n❌ Model {client.model} not available")
        print(f"Download it: ollama pull {client.model}")
    
    print("\n" + "="*60 + "\n")
