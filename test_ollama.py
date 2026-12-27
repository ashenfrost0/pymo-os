"""
═══════════════════════════════════════════════════════════════════
PYMO OS - Ollama Testing Suite
═══════════════════════════════════════════════════════════════════

This comprehensive test suite validates that your Ollama setup is
working correctly. Run this to diagnose any problems.

Usage:
    python local_ai/test_ollama.py

What it tests:
1. Ollama installation
2. Ollama connectivity
3. Model availability
4. Model performance
5. Response quality
"""

import requests
import time
import sys
from typing import Dict, List, Tuple
from config import config
from local_ai.ollama_client import OllamaClient


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'


class OllamaTestSuite:
    """Comprehensive Ollama testing suite"""
    
    def __init__(self):
        """Initialize test suite"""
        self.results: List[Tuple[str, bool, str]] = []
        self.client = OllamaClient()
    
    def print_header(self, text: str):
        """Print a formatted header"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*60}")
        print(f"  {text}")
        print(f"{'='*60}{Colors.END}\n")
    
    def print_test(self, name: str, passed: bool, message: str = ""):
        """Print test result"""
        status = f"{Colors.GREEN}✅ PASS{Colors.END}" if passed else f"{Colors.RED}❌ FAIL{Colors.END}"
        print(f"{status} | {name}")
        if message:
            print(f"      {Colors.YELLOW}{message}{Colors.END}")
        self.results.append((name, passed, message))
    
    def test_1_config_loaded(self) -> bool:
        """Test 1: Check if config is loaded"""
        self.print_header("TEST 1: Configuration")
        
        try:
            print(f"Ollama Host: {config.OLLAMA_HOST}")
            print(f"Default Model: {config.DEFAULT_LOCAL_MODEL}")
            print(f"Local Models: {', '.join(config.LOCAL_MODELS)}")
            print(f"Response Timeout: {config.RESPONSE_TIMEOUT}s")
            print(f"Max Tokens: {config.MAX_TOKENS}")
            
            self.print_test(
                "Configuration loaded",
                True,
                f"From: {config.OLLAMA_HOST}"
            )
            return True
        except Exception as e:
            self.print_test("Configuration loaded", False, str(e))
            return False
    
    def test_2_ollama_installed(self) -> bool:
        """Test 2: Check if Ollama is installed"""
        self.print_header("TEST 2: Ollama Installation")
        
        try:
            import subprocess
            result = subprocess.run(
                ["ollama", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                version = result.stdout.strip()
                print(f"Found: {version}")
                self.print_test("Ollama installed", True, version)
                return True
            else:
                self.print_test(
                    "Ollama installed",
                    False,
                    "Ollama command not found. Install from: https://ollama.ai/"
                )
                return False
        except FileNotFoundError:
            self.print_test(
                "Ollama installed",
                False,
                "Ollama not in PATH. Install from: https://ollama.ai/"
            )
            return False
        except Exception as e:
            self.print_test("Ollama installed", False, str(e))
            return False
    
    def test_3_ollama_running(self) -> bool:
        """Test 3: Check if Ollama server is running"""
        self.print_header("TEST 3: Ollama Server Running")
        
        try:
            response = requests.get(
                f"{config.OLLAMA_HOST}/api/tags",
                timeout=5
            )
            
            if response.status_code == 200:
                print(f"✅ Ollama server is running at {config.OLLAMA_HOST}")
                self.print_test("Ollama server running", True)
                return True
            else:
                self.print_test(
                    "Ollama server running",
                    False,
                    f"Got status {response.status_code}. Try: ollama serve"
                )
                return False
        except requests.exceptions.ConnectionError:
            self.print_test(
                "Ollama server running",
                False,
                f"Cannot connect to {config.OLLAMA_HOST}. Run: ollama serve"
            )
            return False
        except requests.exceptions.Timeout:
            self.print_test(
                "Ollama server running",
                False,
                "Connection timeout. Check if Ollama is running."
            )
            return False
        except Exception as e:
            self.print_test("Ollama server running", False, str(e))
            return False
    
    def test_4_models_available(self) -> bool:
        """Test 4: Check available models"""
        self.print_header("TEST 4: Available Models")
        
        try:
            models = self.client.list_models()
            
            if not models:
                self.print_test(
                    "Models available",
                    False,
                    f"No models found. Download one: ollama pull {config.DEFAULT_LOCAL_MODEL}"
                )
                return False
            
            print(f"Found {len(models)} model(s):")
            for model in models:
                print(f"  - {model}")
            
            # Check if default model is available
            if config.DEFAULT_LOCAL_MODEL in models:
                self.print_test(
                    "Default model available",
                    True,
                    config.DEFAULT_LOCAL_MODEL
                )
                return True
            else:
                self.print_test(
                    "Default model available",
                    False,
                    f"{config.DEFAULT_LOCAL_MODEL} not found. Download: ollama pull {config.DEFAULT_LOCAL_MODEL}"
                )
                return False
        
        except Exception as e:
            self.print_test("Models available", False, str(e))
            return False
    
    def test_5_model_generation(self) -> bool:
        """Test 5: Test model generation"""
        self.print_header("TEST 5: Model Generation")
        
        if not self.client.is_model_available():
            self.print_test(
                "Model generation",
                False,
                f"Model {config.DEFAULT_LOCAL_MODEL} not available"
            )
            return False
        
        try:
            test_prompt = "What is artificial intelligence in one sentence?"
            print(f"Sending prompt: {test_prompt}")
            print("Waiting for response (this may take 30-60 seconds)...")
            print()
            
            start_time = time.time()
            response = self.client.generate(test_prompt)
            elapsed_time = time.time() - start_time
            
            if response.startswith("❌"):
                self.print_test("Model generation", False, response)
                return False
            
            print(f"Response: {response[:200]}...")
            print(f"Time taken: {elapsed_time:.2f}s")
            
            self.print_test(
                "Model generation",
                True,
                f"{len(response)} chars in {elapsed_time:.2f}s"
            )
            return True
        
        except Exception as e:
            self.print_test("Model generation", False, str(e))
            return False
    
    def test_6_performance(self) -> bool:
        """Test 6: Test performance metrics"""
        self.print_header("TEST 6: Performance Metrics")
        
        if not self.client.is_model_available():
            self.print_test("Performance", False, "Model not available")
            return False
        
        try:
            prompts = [
                "Hello",
                "What is Python?",
                "Explain machine learning briefly"
            ]
            
            times = []
            print("Running performance tests...\n")
            
            for i, prompt in enumerate(prompts, 1):
                print(f"Test {i}/3: {prompt}")
                start = time.time()
                response = self.client.generate(prompt)
                elapsed = time.time() - start
                times.append(elapsed)
                print(f"  Time: {elapsed:.2f}s, Length: {len(response)} chars\n")
            
            avg_time = sum(times) / len(times)
            
            # Performance is good if average is under 2 minutes
            is_good = avg_time < 120
            
            self.print_test(
                "Performance",
                is_good,
                f"Average response time: {avg_time:.2f}s"
            )
            return is_good
        
        except Exception as e:
            self.print_test("Performance", False, str(e))
            return False
    
    def test_7_model_info(self) -> bool:
        """Test 7: Get model information"""
        self.print_header("TEST 7: Model Information")
        
        try:
            info = self.client.get_model_info()
            
            if "error" in info:
                self.print_test("Model info", False, info["error"])
                return False
            
            model_name = info.get("name", "Unknown")
            print(f"Model: {model_name}")
            
            if "details" in info:
                details = info["details"]
                print(f"Parameter count: {details.get('parameter_size', 'N/A')}")
                print(f"Quantization: {details.get('quantization_level', 'N/A')}")
            
            self.print_test("Model info", True, model_name)
            return True
        
        except Exception as e:
            self.print_test("Model info", False, str(e))
            return False
    
    def test_8_router_integration(self) -> bool:
        """Test 8: Test AI Router integration"""
        self.print_header("TEST 8: AI Router Integration")
        
        try:
            from core.ai_router import AIRouter
            
            router = AIRouter()
            
            # Check if local AI is detected
            available = router.available_ais
            local_available = available.get("local", False)
            
            print(f"Local AI available: {local_available}")
            print(f"Available AIs: {router.get_available_ais_info()}")
            
            # Test routing
            test_prompts = [
                "Write Python code",
                "What's the latest news?",
                "Hello there"
            ]
            
            print("\nTesting routing:")
            for prompt in test_prompts:
                ai, task = router.route(prompt)
                print(f"  '{prompt[:30]}...' → {task.value} via {ai.value}")
            
            self.print_test("AI Router integration", local_available)
            return local_available
        
        except Exception as e:
            self.print_test("AI Router integration", False, str(e))
            return False
    
    def run_all_tests(self) -> bool:
        """Run all tests"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}")
        print("╔══════════════════════════════════════════════════════════╗")
        print("║          PYMO OS - OLLAMA TESTING SUITE                  ║")
        print("║         Phase 1: Local AI Foundation                     ║")
        print("╚══════════════════════════════════════════════════════════╝")
        print(f"{Colors.END}")
        
        # Run tests
        test_1 = self.test_1_config_loaded()
        test_2 = self.test_2_ollama_installed()
        test_3 = self.test_3_ollama_running()
        test_4 = self.test_4_models_available()
        test_5 = self.test_5_model_generation()
        test_6 = self.test_6_performance()
        test_7 = self.test_7_model_info()
        test_8 = self.test_8_router_integration()
        
        # Print summary
        self.print_summary()
        
        # Determine overall pass/fail
        all_passed = all([test_1, test_2, test_3, test_4, test_5, test_6, test_7, test_8])
        return all_passed
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("TEST SUMMARY")
        
        passed = sum(1 for _, result, _ in self.results if result)
        total = len(self.results)
        percentage = (passed / total * 100) if total > 0 else 0
        
        print(f"Passed: {passed}/{total} ({percentage:.0f}%)\n")
        
        for name, result, message in self.results:
            status = f"{Colors.GREEN}PASS{Colors.END}" if result else f"{Colors.RED}FAIL{Colors.END}"
            print(f"  {status}: {name}")
            if message and not result:
                print(f"         {Colors.YELLOW}{message}{Colors.END}")
        
        print()
        
        if passed == total:
            print(f"{Colors.GREEN}{Colors.BOLD}✨ ALL TESTS PASSED! ✨{Colors.END}")
            print(f"PYMO OS is ready for Phase 2 development!\n")
            return True
        elif passed >= total * 0.5:
            print(f"{Colors.YELLOW}{Colors.BOLD}⚠️ SOME TESTS FAILED{Colors.END}")
            print(f"Check the errors above and try:\n")
            print(f"1. Make sure Ollama is running: {Colors.CYAN}ollama serve{Colors.END}")
            print(f"2. Download the model: {Colors.CYAN}ollama pull llama2{Colors.END}")
            print(f"3. Run tests again: {Colors.CYAN}python local_ai/test_ollama.py{Colors.END}\n")
            return False
        else:
            print(f"{Colors.RED}{Colors.BOLD}❌ CRITICAL FAILURES{Colors.END}")
            print(f"Several tests failed. Check installation:\n")
            print(f"1. Reinstall Ollama: https://ollama.ai/")
            print(f"2. Restart your computer")
            print(f"3. Run: {Colors.CYAN}ollama serve{Colors.END} in a new window\n")
            return False


def main():
    """Main test runner"""
    suite = OllamaTestSuite()
    success = suite.run_all_tests()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
