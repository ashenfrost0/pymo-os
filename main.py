"""
═══════════════════════════════════════════════════════════════════
PYMO OS - Main Entry Point (Phase 1)
═══════════════════════════════════════════════════════════════════

This is the main application for PYMO OS Phase 1.

Features in Phase 1:
✅ Local AI via Ollama
✅ AI Router (intelligent task classification)
✅ Text-based interface
✅ Conversation memory
✅ Error handling

Usage:
    python main.py

Commands:
    Type your question or command and press Enter
    Special commands:
    - 'exit' or 'quit' - Exit PYMO
    - 'status' - Show system status
    - 'models' - List available models
    - 'stats' - Show conversation statistics
    - 'clear' - Clear conversation history
"""

import sys
import time
import logging
from typing import List, Dict, Optional
from config import config
from core.ai_router import AIRouter, AIType, TaskType
from local_ai.ollama_client import OllamaClient

# Setup logging
logging.basicConfig(
    level=config.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PymoOS:
    """
    PYMO OS - Phase 1 Main Application
    
    The orchestrator for local AI conversations.
    """
    
    def __init__(self):
        """Initialize PYMO OS"""
        self.router = AIRouter()
        self.client = OllamaClient()
        self.conversation_history: List[Dict] = []
        self.is_running = False
        
        logger.info("PYMO OS initializing...")
    
    def print_banner(self):
        """Print welcome banner"""
        print("\n" + "="*70)
        print("╔" + "="*68 + "╗")
        print("║" + " "*68 + "║")
        print("║" + "  PYMO OS - PHASE 1: LOCAL AI FOUNDATION".center(68) + "║")
        print("║" + f"  Powered by Ollama + {config.DEFAULT_LOCAL_MODEL.capitalize()}".center(68) + "║")
        print("║" + " "*68 + "║")
        print("╚" + "="*68 + "╝")
        print("="*70)
        print()
        print(f"Welcome, {config.USER_NAME}! I'm {config.PYMO_NAME}.")
        print("Type your question or command. Type 'help' for commands.")
        print()
    
    def print_help(self):
        """Print help information"""
        print("\n" + "-"*70)
        print("PYMO OS - HELP & COMMANDS")
        print("-"*70)
        print()
        print("Commands:")
        print("  exit / quit      - Exit PYMO OS")
        print("  help             - Show this help message")
        print("  status           - Show system status")
        print("  models           - List available AI models")
        print("  stats            - Show conversation statistics")
        print("  clear            - Clear conversation history")
        print("  config           - Show current configuration")
        print()
        print("Usage:")
        print("  Just type your question naturally")
        print("  PYMO will classify your task and select the best AI")
        print("  Examples:")
        print("    - 'What is Python?'")
        print("    - 'Write a function to...'")
        print("    - 'Brainstorm startup ideas'")
        print("    - 'Explain machine learning'")
        print()
        print("-"*70 + "\n")
    
    def print_status(self):
        """Print system status"""
        print("\n" + "-"*70)
        print("PYMO OS - SYSTEM STATUS")
        print("-"*70)
        print()
        
        # Check Ollama
        if self.client.is_available():
            print(f"✅ Ollama Server: Connected ({config.OLLAMA_HOST})")
        else:
            print(f"❌ Ollama Server: Disconnected")
        
        # Check models
        models = self.client.list_models()
        if models:
            print(f"✅ Models Available: {', '.join(models)}")
            current = self.client.model
            if current in models:
                print(f"   Current: {current}")
        else:
            print(f"❌ No models available")
        
        # Router status
        ai_info = self.router.get_available_ais_info()
        print(f"✅ AI Router: Active")
        print(f"   Local AI: {'✅' if ai_info['local_available'] else '❌'}")
        print(f"   Cloud AI: {'✅' if ai_info['cloud_available'] else '❌'}")
        
        # Conversation
        print(f"📊 Conversation: {len(self.conversation_history)} exchanges")
        
        print()
        print("-"*70 + "\n")
    
    def print_models(self):
        """Print available models"""
        print("\n" + "-"*70)
        print("AVAILABLE AI MODELS")
        print("-"*70)
        print()
        
        models = self.client.list_models()
        if models:
            for i, model in enumerate(models, 1):
                is_default = "✓" if model == self.client.model else " "
                print(f"  [{is_default}] {i}. {model}")
        else:
            print("  ❌ No models installed")
            print(f"\n  Download models with:")
            print(f"    ollama pull llama2")
            print(f"    ollama pull mistral")
            print(f"    ollama pull phi-3")
        
        print()
        print("-"*70 + "\n")
    
    def print_stats(self):
        """Print conversation statistics"""
        print("\n" + "-"*70)
        print("CONVERSATION STATISTICS")
        print("-"*70)
        print()
        
        stats = self.router.get_stats()
        print(f"Total Exchanges: {stats['tasks_routed']}")
        
        if 'task_breakdown' in stats:
            print(f"\nTask Breakdown:")
            for task_type, count in stats['task_breakdown'].items():
                print(f"  - {task_type}: {count}")
        
        if 'most_common_task' in stats and stats['most_common_task']:
            print(f"\nMost Common: {stats['most_common_task']}")
        
        print()
        print("-"*70 + "\n")
    
    def process_command(self, user_input: str) -> bool:
        """
        Process special commands.
        Returns False if should exit, True to continue.
        """
        command = user_input.lower().strip()
        
        if command in ["exit", "quit", "bye"]:
            self.print_goodbye()
            return False
        
        elif command == "help":
            self.print_help()
            return True
        
        elif command == "status":
            self.print_status()
            return True
        
        elif command == "models":
            self.print_models()
            return True
        
        elif command == "stats":
            self.print_stats()
            return True
        
        elif command == "clear":
            self.conversation_history = []
            print("✅ Conversation history cleared")
            return True
        
        elif command == "config":
            config.print_config()
            return True
        
        else:
            # Not a command, treat as regular input
            return None
    
    def generate_response(self, user_input: str) -> str:
        """
        Generate a response to user input.
        
        Process:
        1. Route request (task classification)
        2. Select AI
        3. Get system prompt
        4. Generate response
        5. Store in history
        """
        
        # Route the request
        ai_type, task_type = self.router.route(user_input)
        
        if ai_type is None:
            return "❌ Error: No AI systems available. Check Ollama is running."
        
        # Phase 1: Only supports LOCAL AI
        if ai_type != AIType.LOCAL:
            return "⚠️ Phase 1 only supports local AI. Cloud integration coming in Phase 8."
        
        # Get system prompt for this task
        system_prompt = self.router.get_system_prompt(task_type)
        
        # Show thinking
        print(f"\n🔄 Processing ({task_type.value} task)...")
        print()
        
        try:
            # Generate response
            start_time = time.time()
            response = self.client.generate(
                prompt=user_input,
                system_prompt=system_prompt,
                temperature=0.7,
                max_tokens=config.MAX_TOKENS
            )
            elapsed_time = time.time() - start_time
            
            if response.startswith("❌"):
                return response
            
            # Store in history
            self.conversation_history.append({
                "user": user_input,
                "assistant": response,
                "task_type": task_type.value,
                "ai_used": ai_type.value,
                "time_taken": elapsed_time
            })
            
            return response
        
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return f"❌ Error: {str(e)}"
    
    def print_goodbye(self):
        """Print goodbye message"""
        print("\n" + "-"*70)
        print(f"Goodbye, {config.USER_NAME}! Thanks for using PYMO OS.")
        print("-"*70)
        print()
    
    def run(self):
        """Main REPL loop"""
        self.is_running = True
        self.print_banner()
        
        # Check if Ollama is available
        if not self.client.is_available():
            print("❌ ERROR: Ollama is not running!")
            print()
            print("To start PYMO, you need Ollama running in another terminal:")
            print()
            print("  1. Open a new Command Prompt/Terminal")
            print("  2. Run: ollama serve")
            print("  3. Run PYMO: python main.py")
            print()
            return
        
        # Check if model is available
        if not self.client.is_model_available():
            print(f"❌ ERROR: Model '{self.client.model}' not found!")
            print()
            print("Download the model:")
            print(f"  ollama pull {self.client.model}")
            print()
            print("Available models to download:")
            print("  ollama pull llama2")
            print("  ollama pull mistral")
            print("  ollama pull phi-3")
            print()
            return
        
        print(f"✅ {self.client.model.capitalize()} model loaded and ready!")
        print()
        
        # Main conversation loop
        while self.is_running:
            try:
                # Get user input
                user_input = input(f"{config.PYMO_NAME} > ").strip()
                
                if not user_input:
                    continue
                
                # Check if it's a command
                command_result = self.process_command(user_input)
                
                if command_result is False:
                    # Exit command
                    break
                elif command_result is True:
                    # Command processed
                    continue
                
                # Generate and print response
                response = self.generate_response(user_input)
                
                print()
                print(f"{config.PYMO_NAME}: {response}")
                print()
            
            except KeyboardInterrupt:
                print("\n\n^C - Exiting PYMO...")
                break
            
            except Exception as e:
                logger.error(f"Error in main loop: {e}")
                print(f"❌ Error: {str(e)}")
                print()
        
        self.print_goodbye()
    
    def get_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history


def main():
    """Main entry point"""
    try:
        app = PymoOS()
        app.run()
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        logger.exception("Fatal error")
        sys.exit(1)


if __name__ == "__main__":
    main()
