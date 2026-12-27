"""
═══════════════════════════════════════════════════════════════════
PYMO OS - AI Router Module
═══════════════════════════════════════════════════════════════════

The AI Router is the brain of PYMO. It decides:
- Which AI to use for each task
- How to handle requests
- How to format responses
- Which model is best for the job

This is what makes PYMO intelligent and orchestrated.

For Phase 1: We only use LOCAL AI (Ollama)
For Phase 8+: We'll add cloud AI selection logic
"""

import logging
from typing import Dict, List, Optional, Tuple
from enum import Enum
from config import config

# Setup logging
logging.basicConfig(level=config.LOG_LEVEL)
logger = logging.getLogger(__name__)


class AIType(Enum):
    """Types of AI available"""
    LOCAL = "local"           # Ollama (Phase 1)
    CLOUD_OPENAI = "openai"   # ChatGPT (Phase 8)
    CLOUD_CLAUDE = "claude"   # Claude (Phase 8)
    CLOUD_PERPLEXITY = "perplexity"  # Live info (Phase 8)
    CLOUD_GEMINI = "gemini"   # Multimodal (Phase 8)


class TaskType(Enum):
    """Types of tasks PYMO handles"""
    GENERAL = "general"       # General conversation
    CODING = "coding"         # Code generation/debugging
    BRAINSTORM = "brainstorm" # Creative thinking
    RESEARCH = "research"     # Live data/news
    ANALYSIS = "analysis"     # Data analysis
    AUTOMATION = "automation" # PC control
    LEARNING = "learning"     # Study mode
    REASONING = "reasoning"   # Complex reasoning


class AIRouter:
    """
    The central AI routing system for PYMO OS.
    
    Routes requests to the appropriate AI based on:
    - Task type
    - Available APIs
    - Network status
    - Request context
    
    Phase 1: Local AI only
    Phase 8+: Hybrid local + cloud
    """
    
    def __init__(self):
        """Initialize the AI Router"""
        self.available_ais = self._detect_available_ais()
        self.default_ai = AIType.LOCAL
        self.task_history: List[Dict] = []
        logger.info("✅ AI Router initialized")
    
    def _detect_available_ais(self) -> Dict[AIType, bool]:
        """
        Detect which AI systems are available.
        
        Phase 1: Only checks for Ollama (local)
        Phase 8+: Will check for cloud APIs
        """
        available = {}
        
        # Check local AI (Ollama)
        try:
            from local_ai.ollama_client import OllamaClient
            client = OllamaClient()
            if client.is_available():
                available[AIType.LOCAL] = True
                logger.info("✅ Local AI (Ollama) is available")
            else:
                available[AIType.LOCAL] = False
                logger.warning("⚠️ Local AI (Ollama) not available")
        except Exception as e:
            available[AIType.LOCAL] = False
            logger.warning(f"⚠️ Could not detect Ollama: {e}")
        
        # Phase 8: Check cloud APIs
        if config.OPENAI_API_KEY:
            available[AIType.CLOUD_OPENAI] = True
            logger.info("✅ Cloud AI (OpenAI) is available")
        else:
            available[AIType.CLOUD_OPENAI] = False
        
        if config.ANTHROPIC_API_KEY:
            available[AIType.CLOUD_CLAUDE] = True
            logger.info("✅ Cloud AI (Claude) is available")
        else:
            available[AIType.CLOUD_CLAUDE] = False
        
        if config.PERPLEXITY_API_KEY:
            available[AIType.CLOUD_PERPLEXITY] = True
            logger.info("✅ Cloud AI (Perplexity) is available")
        else:
            available[AIType.CLOUD_PERPLEXITY] = False
        
        if config.GOOGLE_API_KEY:
            available[AIType.CLOUD_GEMINI] = True
            logger.info("✅ Cloud AI (Gemini) is available")
        else:
            available[AIType.CLOUD_GEMINI] = False
        
        return available
    
    def classify_task(self, prompt: str) -> TaskType:
        """
        Classify what type of task the user is asking for.
        
        Simple keyword-based classification for Phase 1.
        Phase 8+: Use ML to classify.
        
        Args:
            prompt: User's input text
            
        Returns:
            TaskType classification
        """
        prompt_lower = prompt.lower()
        
        # Coding task keywords
        coding_keywords = [
            "code", "python", "javascript", "debug", "function",
            "write code", "fix", "error", "bug", "compile"
        ]
        if any(keyword in prompt_lower for keyword in coding_keywords):
            return TaskType.CODING
        
        # Research/live data keywords
        research_keywords = [
            "news", "latest", "today", "current", "weather",
            "stock", "trending", "update", "real-time"
        ]
        if any(keyword in prompt_lower for keyword in research_keywords):
            return TaskType.RESEARCH
        
        # Brainstorming keywords
        brainstorm_keywords = [
            "brainstorm", "idea", "creative", "imagine", "startup",
            "business", "plan", "strategy", "think about"
        ]
        if any(keyword in prompt_lower for keyword in brainstorm_keywords):
            return TaskType.BRAINSTORM
        
        # Analysis keywords
        analysis_keywords = [
            "analyze", "analysis", "data", "explain", "why",
            "how", "breakdown", "examine"
        ]
        if any(keyword in prompt_lower for keyword in analysis_keywords):
            return TaskType.ANALYSIS
        
        # Learning keywords
        learning_keywords = [
            "learn", "study", "teach", "explain", "tutorial",
            "how to", "guide", "help me understand"
        ]
        if any(keyword in prompt_lower for keyword in learning_keywords):
            return TaskType.LEARNING
        
        # Default to general conversation
        return TaskType.GENERAL
    
    def select_ai(self, task_type: TaskType) -> Optional[AIType]:
        """
        Select the best AI for a given task type.
        
        Phase 1 Logic:
        - Everything uses LOCAL (Ollama) since it's all we have
        
        Phase 8+ Logic:
        - Coding → Claude (best for code)
        - Research → Perplexity (live data)
        - Brainstorm → ChatGPT (creative)
        - General → Local (fast, offline)
        - Multimodal → Gemini (vision)
        
        Args:
            task_type: Type of task
            
        Returns:
            Selected AIType, or None if no suitable AI available
        """
        
        # Phase 1: Always use local AI
        if self.available_ais.get(AIType.LOCAL, False):
            return AIType.LOCAL
        
        # Fallback: If local not available, find any available AI
        for ai_type in [AIType.CLOUD_CLAUDE, AIType.CLOUD_OPENAI, 
                        AIType.CLOUD_GEMINI, AIType.CLOUD_PERPLEXITY]:
            if self.available_ais.get(ai_type, False):
                logger.warning(f"Local AI not available, falling back to {ai_type.value}")
                return ai_type
        
        logger.error("❌ No AI systems available!")
        return None
    
    def route(self, prompt: str) -> Tuple[AIType, TaskType]:
        """
        Route a request to the appropriate AI and task type.
        
        This is the main decision-making function.
        
        Args:
            prompt: User's input text
            
        Returns:
            Tuple of (selected_ai, task_type)
        """
        # Classify the task
        task_type = self.classify_task(prompt)
        
        # Select the AI
        ai_type = self.select_ai(task_type)
        
        # Log the routing decision
        logger.debug(f"Routed: {task_type.value} → {ai_type.value if ai_type else 'ERROR'}")
        
        # Track in history
        self.task_history.append({
            "prompt": prompt,
            "task_type": task_type.value,
            "ai_selected": ai_type.value if ai_type else "none"
        })
        
        return ai_type, task_type
    
    def get_system_prompt(self, task_type: TaskType) -> str:
        """
        Get the system prompt for a given task type.
        
        This tells the AI how to behave for specific tasks.
        
        Args:
            task_type: Type of task
            
        Returns:
            System prompt string
        """
        
        base_personality = f"""You are {config.PYMO_NAME}, an intelligent AI assistant.
Personality: {config.PERSONALITY_DESCRIPTION}
Address the user as: {config.USER_NAME}
Be helpful, knowledgeable, and opinionated.
Feel free to give your perspective and recommendations."""
        
        task_prompts = {
            TaskType.CODING: base_personality + """
Task: Code generation and debugging
- Provide complete, working code
- Explain code line by line
- Include error handling
- Use best practices
- Add comments""",
            
            TaskType.BRAINSTORM: base_personality + """
Task: Brainstorming and ideation
- Think creatively and expansively
- Consider multiple angles
- Give your honest opinion
- Discuss feasibility
- Suggest next steps""",
            
            TaskType.RESEARCH: base_personality + """
Task: Research and information gathering
- Provide current, accurate information
- Cite sources when possible
- Explain context and relevance
- Highlight important details
- Offer additional resources""",
            
            TaskType.ANALYSIS: base_personality + """
Task: Analysis and explanation
- Break down complex topics
- Explain step by step
- Provide examples
- Draw conclusions
- Suggest applications""",
            
            TaskType.LEARNING: base_personality + """
Task: Educational and teaching
- Explain clearly
- Use examples and analogies
- Build on fundamentals
- Check understanding
- Suggest practice exercises""",
            
            TaskType.GENERAL: base_personality + """
Task: General conversation
- Be conversational and natural
- Answer questions helpfully
- Share your perspective
- Ask clarifying questions
- Be engaging and friendly"""
        }
        
        return task_prompts.get(task_type, base_personality)
    
    def get_available_ais_info(self) -> Dict:
        """Get information about available AI systems"""
        return {
            "local_available": self.available_ais.get(AIType.LOCAL, False),
            "cloud_available": any([
                self.available_ais.get(AIType.CLOUD_OPENAI, False),
                self.available_ais.get(AIType.CLOUD_CLAUDE, False),
                self.available_ais.get(AIType.CLOUD_PERPLEXITY, False),
                self.available_ais.get(AIType.CLOUD_GEMINI, False),
            ]),
            "default_ai": self.default_ai.value,
            "all_ais": {
                ai.value: available 
                for ai, available in self.available_ais.items()
            }
        }
    
    def get_stats(self) -> Dict:
        """Get routing statistics"""
        if not self.task_history:
            return {"tasks_routed": 0}
        
        task_counts = {}
        for task in self.task_history:
            task_type = task["task_type"]
            task_counts[task_type] = task_counts.get(task_type, 0) + 1
        
        return {
            "tasks_routed": len(self.task_history),
            "task_breakdown": task_counts,
            "most_common_task": max(task_counts, key=task_counts.get) if task_counts else None
        }


# Create a global router instance
if __name__ == "__main__":
    # Test the router
    print("\n" + "="*60)
    print("PYMO OS - AI ROUTER TEST")
    print("="*60)
    
    router = AIRouter()
    
    # Test task classification
    test_prompts = [
        "Write me a Python function to calculate fibonacci",
        "What's the latest news about AI?",
        "Help me brainstorm startup ideas",
        "Explain how neural networks work",
        "Hello, how are you?"
    ]
    
    for prompt in test_prompts:
        ai, task = router.route(prompt)
        print(f"\n📝 Prompt: {prompt}")
        print(f"📊 Task Type: {task.value}")
        print(f"🤖 AI Selected: {ai.value if ai else 'NONE'}")
    
    print("\n" + "="*60)
    print("Router Stats:", router.get_stats())
    print("="*60 + "\n")
