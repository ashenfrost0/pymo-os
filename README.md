# PYMO OS - Phase 1: Local AI Foundation

Welcome to **PYMO OS** - a futuristic AI operating system inspired by JARVIS and FRIDAY from Iron Man.

**Phase 1** establishes the foundation: offline AI, intelligent routing, and a conversation interface.

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Installation](#installation)
3. [Running PYMO](#running-pymo)
4. [Commands](#commands)
5. [Architecture](#architecture)
6. [Testing](#testing)
7. [Troubleshooting](#troubleshooting)
8. [What's Next](#whats-next)

---

## 🚀 Quick Start

### Prerequisites

- Windows 10+, Mac, or Linux
- 8GB RAM minimum (16GB recommended)
- 5GB free disk space for models

### Installation (5 minutes)

```bash
# 1. Install Python (https://www.python.org/downloads/)
#    Remember to check "Add Python to PATH"

# 2. Install Ollama (https://ollama.ai/)
#    Restart your computer after installation

# 3. Create PYMO_OS project folder
mkdir PYMO_OS
cd PYMO_OS

# 4. Copy all files from Phase 1 guide into this folder

# 5. Install Python packages
pip install -r requirements.txt

# 6. Download AI model (takes 10-20 minutes)
ollama pull llama2

# 7. Start Ollama server (keep this window open)
ollama serve

# 8. In a NEW terminal, run PYMO
python main.py
```

---

## 💾 Installation

### Step 1: Install Python 3.10+

Download from: https://www.python.org/downloads/

**IMPORTANT:** During installation, check "Add Python to PATH"

Verify:
```bash
python --version
```

Should show: `Python 3.10.x` or higher

### Step 2: Install Ollama

Download from: https://ollama.ai/

Run installer and restart your computer.

Verify:
```bash
ollama --version
```

### Step 3: Setup PYMO_OS Project

```bash
# Create folder
mkdir PYMO_OS
cd PYMO_OS

# Create subdirectories
mkdir core gui overlays automation workflows monitoring memory vision remote plugins agents local_ai cloud_ai security data
```

### Step 4: Create Files

Copy all files from the Phase 1 guide into the `PYMO_OS` folder:

```
PYMO_OS/
├── .env                  ← Copy from guide
├── config.py             ← Copy from guide
├── main.py               ← Copy from guide
├── requirements.txt      ← Copy from guide
├── README.md             ← Copy from guide
├── core/
│   ├── __init__.py       ← Empty file
│   └── ai_router.py      ← Copy from guide
└── local_ai/
    ├── __init__.py       ← Empty file
    ├── ollama_client.py  ← Copy from guide
    └── test_ollama.py    ← Copy from guide
```

### Step 5: Install Python Packages

```bash
# In PYMO_OS folder
pip install -r requirements.txt
```

This installs all required Python libraries. It may take a few minutes.

### Step 6: Download AI Model

```bash
# Download Llama2 model (4GB, takes 10-20 minutes)
ollama pull llama2

# Verify it was downloaded
ollama list
# Should show "llama2"
```

---

## ▶️ Running PYMO

PYMO requires two terminals open:

### Terminal 1: Ollama Server

```bash
ollama serve
```

Keep this running. You should see: `Listening on 127.0.0.1:11434`

### Terminal 2: PYMO Application

```bash
cd PYMO_OS
python main.py
```

You'll see:
```
╔════════════════════════════════════════════════════════════╗
║  PYMO OS - PHASE 1: LOCAL AI FOUNDATION                  ║
║  Powered by Ollama + Llama2                              ║
╚════════════════════════════════════════════════════════════╝

Welcome, Boss! I'm PYMO.
Type your question or command. Type 'help' for commands.

PYMO > _
```

Type your question and press Enter!

---

## 📝 Commands

Type these in PYMO:

### Help Commands

```
help              Show help message
status            Show system status
models            List available models
stats             Show conversation statistics
config            Show configuration
clear             Clear conversation history
```

### Exit Commands

```
exit              Exit PYMO
quit              Exit PYMO
bye               Exit PYMO (and goodbye message)
```

### Examples

```
PYMO > What is artificial intelligence?
PYMO > Write Python code to sort a list
PYMO > Brainstorm startup ideas for AI
PYMO > Explain machine learning
```

---

## 🏗️ Architecture

### Core Components

#### 1. **config.py** - Configuration Manager
- Loads settings from `.env` file
- Manages Ollama host, model selection, timeout values
- Centralized configuration for all modules

#### 2. **core/ai_router.py** - AI Orchestration
- Routes requests to appropriate AI based on task type
- Classifies tasks: coding, brainstorming, research, analysis, learning, general
- Selects best AI for each task
- Generates context-specific system prompts
- Tracks conversation history

Task Classification:
- **Coding** → code-focused responses
- **Brainstorming** → creative thinking
- **Research** → live data focus (Phase 8+)
- **Analysis** → detailed breakdown
- **Learning** → educational focus
- **General** → natural conversation

#### 3. **local_ai/ollama_client.py** - Ollama Interface
- HTTP client for Ollama API
- Model management (list, pull, info)
- Text generation
- Chat interface
- Error handling

#### 4. **main.py** - PYMO Application
- Main REPL (Read-Eval-Print Loop)
- User interaction
- Command processing
- Response generation
- Conversation management

### Data Flow

```
User Input
    ↓
[Command Check] → Special command? → Process & return
    ↓ No
[AI Router] → Classify task → Select AI → Get system prompt
    ↓
[Ollama Client] → Send to local model with prompt
    ↓
[Response] → Display to user
    ↓
[Memory] → Store in conversation history
```

### File Organization

```
PYMO_OS/
├── core/                 ← AI orchestration logic
│   ├── __init__.py
│   └── ai_router.py      ← Task routing and classification
├── local_ai/             ← Local AI (Ollama)
│   ├── __init__.py
│   ├── ollama_client.py  ← Ollama API client
│   └── test_ollama.py    ← Testing suite
├── gui/                  ← GUI (Phase 4+)
├── overlays/             ← Visual overlays (Phase 5+)
├── automation/           ← PC automation (Phase 6+)
├── memory/               ← Memory system (Phase 7+)
├── vision/               ← Screen vision (Phase 5+)
├── cloud_ai/             ← Cloud AI (Phase 8+)
├── plugins/              ← Plugin system
├── data/                 ← Database, files
├── config.py             ← Configuration
├── main.py               ← Main application
├── requirements.txt      ← Python packages
├── .env                  ← Environment variables
└── README.md             ← This file
```

---

## 🧪 Testing

### Run Test Suite

```bash
python local_ai/test_ollama.py
```

This runs 8 comprehensive tests:

1. ✅ Configuration loaded
2. ✅ Ollama installed
3. ✅ Ollama server running
4. ✅ Models available
5. ✅ Model generation works
6. ✅ Performance metrics
7. ✅ Model information
8. ✅ AI Router integration

### Expected Output

```
════════════════════════════════════════════════════════════
  TEST 1: Configuration
════════════════════════════════════════════════════════════

Ollama Host: http://localhost:11434
Default Model: llama2
...

✅ PASS | Configuration loaded
✅ PASS | Ollama installed
✅ PASS | Ollama server running
✅ PASS | Models available
✅ PASS | Model generation
✅ PASS | Performance
✅ PASS | Model info
✅ PASS | AI Router integration

════════════════════════════════════════════════════════════
TEST SUMMARY
════════════════════════════════════════════════════════════

Passed: 8/8 (100%)

✨ ALL TESTS PASSED! ✨
PYMO OS is ready for Phase 2 development!
```

### Test the AI Router

```bash
python core/ai_router.py
```

Output shows task classification:

```
📝 Prompt: Write me a Python function to calculate fibonacci
📊 Task Type: coding
🤖 AI Selected: local
```

---

## 🔧 Troubleshooting

### Error: "python is not recognized"

**Cause:** Python not added to PATH

**Fix:**
1. Reinstall Python
2. During installation, CHECK "Add Python to PATH"
3. Restart computer
4. Try again

### Error: "ollama is not recognized"

**Cause:** Ollama not installed or needs restart

**Fix:**
1. Install Ollama: https://ollama.ai/
2. Restart your computer
3. Try again

### Error: "Cannot connect to Ollama"

**Cause:** Ollama server not running

**Fix:**
1. Open a new terminal/command prompt
2. Run: `ollama serve`
3. Keep that window open
4. In another terminal, run PYMO

### Error: "llama2 not found"

**Cause:** Model not downloaded

**Fix:**
```bash
ollama pull llama2
# Wait for download to complete
```

### Error: "Response timed out"

**Cause:** Model is slow (normal for first response)

**Fix:**
- First response takes 30-60 seconds
- Subsequent responses are faster
- Be patient!

### Error: "Empty response from model"

**Cause:** Model didn't generate output

**Fix:**
1. Try a different prompt
2. Try restarting Ollama
3. Try a simpler prompt (e.g., "Hello")

### Slow Performance

**Cause:** Large language model needs time to think

**Expected:**
- First load: 30-60 seconds
- Subsequent: 10-30 seconds depending on prompt

**Optimization:**
- Use smaller model: `ollama pull phi-3` (smaller but faster)
- Reduce MAX_TOKENS in .env
- More RAM helps significantly

---

## 📚 What's Next: Phase 2

Phase 2 adds:
- **Enhanced AI Router** - Better task classification using ML
- **Multiple Local Models** - Llama2, Mistral, Phi-3
- **Model Selection** - Choose best model per task
- **Context Management** - Longer conversation context
- **Performance Optimization** - Caching, parallelization

Then Phase 3+ adds:
- Voice system (wake word, speech-to-text, TTS)
- PyQt6 GUI with animations
- Screen vision and overlays
- PC automation
- Memory system (SQLite, semantic search)
- Cloud AI integration (OpenAI, Claude, Perplexity)
- Phone control (Telegram bot)

---

## 🤝 Contributing

PYMO OS is a learning project. To extend it:

1. Create new modules in relevant folders
2. Follow the existing code style
3. Add tests for new features
4. Update documentation
5. Test thoroughly before running

---

## 📜 License

This is an educational project. Use freely for learning.

---

## 🙋 Getting Help

1. **Check troubleshooting above** - Most issues are solved there
2. **Run test suite** - `python local_ai/test_ollama.py`
3. **Check logs** - Look at printed debug messages
4. **Restart Ollama** - Often fixes connection issues
5. **Check .env** - Make sure OLLAMA_HOST is correct

---

## 🎯 Key Concepts for Phase 1

### What is Ollama?

Ollama lets you run AI models locally:
- No API keys needed
- No internet required (after model download)
- Complete privacy
- Fast responses
- Works offline

### What is AI Router?

The AI Router intelligently routes requests:
- Classifies task type
- Selects appropriate AI
- Generates context-specific prompts
- Manages conversation flow

### What is a System Prompt?

Instructions given to the AI to control behavior:
- Sets personality
- Defines task focus
- Guides response style
- Manages context

---

## 📊 Performance Expectations

**First response:** 30-60 seconds (model loading)
**Typical response:** 10-30 seconds
**Short response:** 5-10 seconds
**Very short response:** 2-5 seconds

Depends on:
- Model size (Llama2 is ~7B parameters)
- Prompt length
- Response length
- Your computer specs

---

## 🔐 Security Notes

Phase 1 is completely local and offline:
- ✅ No data sent to internet
- ✅ No API keys needed
- ✅ No login required
- ✅ Complete privacy

Phase 8+ will add cloud APIs - always handle API keys securely.

---

## 📈 Roadmap

- **Phase 1** ✅ - Local AI foundation (YOU ARE HERE)
- **Phase 2** - Enhanced AI Router
- **Phase 3** - Voice system
- **Phase 4** - GUI dashboard
- **Phase 5** - Screen vision & overlays
- **Phase 6** - PC automation
- **Phase 7** - Memory system
- **Phase 8** - Cloud AI integration
- **Phase 9** - Workflows & modes
- **Phase 10** - Real-time information
- **Phase 11** - Phone integration
- **Phase 12** - Production polish

---

## ✨ Success Indicators

Phase 1 is working when:

✅ `python local_ai/test_ollama.py` passes all tests
✅ `ollama list` shows llama2
✅ `python main.py` starts without errors
✅ You can type prompts and get responses
✅ AI Router correctly classifies tasks

---

**Welcome to the future of AI assistants! 🚀**

Built with ❤️ for the AI enthusiast in all of us.

---

*Last Updated: 2024*
*PYMO OS - Phase 1: Local AI Foundation*
