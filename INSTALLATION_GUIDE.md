# PYMO OS Phase 1 - Complete Installation Guide

This is the **DEFINITIVE** step-by-step guide for beginners. Follow every step exactly.

---

## 📋 Prerequisites Check

Before starting, check what you have:

### Windows Users

**Opening Command Prompt:**
1. Press `Windows Key + R`
2. Type: `cmd`
3. Press Enter
4. You now have Command Prompt open

**Opening PowerShell (alternative):**
1. Press `Windows Key + R`
2. Type: `powershell`
3. Press Enter

### Mac/Linux Users

**Opening Terminal:**
1. Press `Cmd + Space`
2. Type: `terminal`
3. Press Enter

---

## ✅ Step 1: Install Python (15 minutes)

### Check if Python is Already Installed

Open Command Prompt and type:
```bash
python --version
```

If you see `Python 3.10.x` or higher, **skip to Step 2**.

If you see error or Python 2.x, **install Python**.

### Download Python

1. Go to: **https://www.python.org/downloads/**
2. Click the big yellow **"Download Python 3.12"** button
   - (Or latest version available)
3. The file will download to your Downloads folder

### Install Python

1. Find the downloaded file in Downloads folder (usually `python-3.12.x.exe`)
2. **Double-click it** to run installer
3. **VERY IMPORTANT:** Check the box that says:
   ```
   ☑ Add Python to PATH
   ```
4. Click **"Install Now"**
5. Wait for installation to complete (2-3 minutes)
6. Click **"Close"**

### Verify Installation

Open a NEW Command Prompt (important - new window):

```bash
python --version
```

You should see:
```
Python 3.12.0
```

If yes ✅, continue to Step 2.
If no ❌, reinstall Python and make sure to check "Add Python to PATH".

---

## ✅ Step 2: Install Ollama (5 minutes)

### Download Ollama

1. Go to: **https://ollama.ai/**
2. Click **"Download"**
3. Choose your operating system:
   - Windows → Download for Windows
   - Mac → Download for Mac
   - Linux → Download for Linux
4. The installer will download

### Install Ollama

1. Find the downloaded file (usually `OllamaSetup.exe` on Windows)
2. **Double-click it**
3. Click **"Install"**
4. **IMPORTANT:** The installer will restart your computer
   - Click **"Yes"** when asked
5. After restart, Ollama runs in the background

### Verify Installation

Open Command Prompt and type:
```bash
ollama --version
```

You should see:
```
ollama version 0.1.x
```

If yes ✅, continue to Step 3.
If no ❌, restart your computer and try again.

---

## ✅ Step 3: Create Project Folder (5 minutes)

### Create the Main Folder

Open Command Prompt:

```bash
# Create PYMO_OS folder
mkdir PYMO_OS

# Move into it
cd PYMO_OS
```

You are now inside `PYMO_OS` folder.

### Create Subfolders

Copy and paste this entire block into Command Prompt:

```bash
mkdir core
mkdir gui
mkdir overlays
mkdir automation
mkdir workflows
mkdir monitoring
mkdir memory
mkdir vision
mkdir remote
mkdir plugins
mkdir agents
mkdir local_ai
mkdir cloud_ai
mkdir security
mkdir data
```

### Verify Folders Were Created

Type:
```bash
dir
```

You should see all the folders listed. ✅

---

## ✅ Step 4: Download Files from Phase 1 Guide

Now you need to create the Python files in your PYMO_OS folder.

### Option A: Copy-Paste Method (Easiest for Beginners)

1. **Install VS Code**: https://code.visualstudio.com/
   - Run installer
   - Click "Next" through all screens
   - Click "Install"
   - Click "Finish"

2. **Open PYMO_OS in VS Code:**
   - Open VS Code
   - File → Open Folder
   - Navigate to PYMO_OS folder
   - Click "Select Folder"

3. **Create Files:**
   - You'll see your folders in the left sidebar
   - Right-click on empty space
   - Select "New File"
   - Name it: `config.py`
   - Right-click the file that appears in left sidebar
   - Select "Open"
   - Copy-paste the code from the Phase 1 guide
   - Save it (Ctrl+S)

4. **Repeat for each file:**
   - `config.py` → in root PYMO_OS folder
   - `main.py` → in root PYMO_OS folder
   - `requirements.txt` → in root PYMO_OS folder
   - `.env` → in root PYMO_OS folder
   - `README.md` → in root PYMO_OS folder
   - `core/__init__.py` → right-click core folder, new file
   - `core/ai_router.py` → in core folder
   - `local_ai/__init__.py` → in local_ai folder
   - `local_ai/ollama_client.py` → in local_ai folder
   - `local_ai/test_ollama.py` → in local_ai folder

### Option B: Command Line Method (For experienced users)

If you're comfortable with command line, you can create empty files:

```bash
type nul > config.py
type nul > main.py
type nul > requirements.txt
type nul > .env
```

Then paste code using a text editor.

---

## ✅ Step 5: Install Python Packages (5 minutes)

Open Command Prompt in your PYMO_OS folder:

```bash
# Navigate to PYMO_OS folder (if not already there)
cd C:\Users\YourUsername\PYMO_OS

# Install all required packages
pip install -r requirements.txt
```

This will take a few minutes. You'll see packages being downloaded:

```
Collecting ollama==0.1.15
Downloading ollama-0.1.15.tar.gz...
Installing collected packages: ollama, requests, PyQt6...
Successfully installed ollama requests PyQt6 PyQt6-sip...
```

When it finishes, you should see:
```
Successfully installed [list of packages]
```

If you get any errors:
1. Make sure you're in the PYMO_OS folder
2. Make sure Python is installed
3. Try running: `python -m pip install --upgrade pip`
4. Try again

---

## ✅ Step 6: Download AI Model (15 minutes)

Open Command Prompt and type:

```bash
ollama pull llama2
```

**This will take 10-20 minutes** depending on your internet speed.

You'll see progress:
```
pulling manifest
pulling 2c05b135fa6d...
pulling 8e8705a0619f...
pulling ecd326f63c18...
pulling 56496320322d...
pulling 6b73a36371aa...
pulling 0bea76edb186...
pulling 5c40403db630...
pulling e187f91ecd26...
pulling a4269171eec6...
verifying sha256 digest
writing manifest
removing any unused layers
success
```

### Verify Model Downloaded

```bash
ollama list
```

You should see:
```
NAME            ID              SIZE    MODIFIED
llama2          e1d51bf9afa    4.0 GB  22 seconds ago
```

If yes ✅, continue to Step 7.

---

## ✅ Step 7: Start Ollama Server (Continuous)

**Open a NEW Command Prompt window** (don't close the existing one).

Type:
```bash
ollama serve
```

You should see:
```
time=2024-01-01T12:00:00.000Z level=INFO msg="Listening on 127.0.0.1:11434"
```

**Keep this window open!** This is the Ollama server running.

---

## ✅ Step 8: Run the Test Suite (5 minutes)

**Open ANOTHER NEW Command Prompt window**.

Navigate to PYMO_OS:
```bash
cd C:\Users\YourUsername\PYMO_OS
```

Run the test suite:
```bash
python local_ai/test_ollama.py
```

You'll see comprehensive tests:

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

✨ ALL TESTS PASSED! ✨
```

If ALL tests pass ✅, you're ready for Step 9!

If any tests fail ❌:
- Check the error message
- See Troubleshooting section
- Make sure Ollama server is running in the other window

---

## ✅ Step 9: Start PYMO OS (THE MOMENT!)

In the Command Prompt window where you ran the tests:

```bash
python main.py
```

You'll see:

```
════════════════════════════════════════════════════════════════════
║  PYMO OS - PHASE 1: LOCAL AI FOUNDATION                          ║
║  Powered by Ollama + Llama2                                      ║
════════════════════════════════════════════════════════════════════

✅ llama2 model loaded and ready!

Welcome, Boss! I'm PYMO.
Type your question or command. Type 'help' for commands.

PYMO > _
```

**🎉 YOU DID IT!** 🎉

PYMO is running!

---

## 🤖 Test PYMO with Prompts

Try these prompts (they take 10-30 seconds each):

### Simple Test
```
PYMO > Hello
```

Expected: PYMO says hello back

### Question Test
```
PYMO > What is artificial intelligence?
```

Expected: PYMO explains AI

### Coding Test
```
PYMO > Write a Python function to add two numbers
```

Expected: PYMO writes Python code

### Brainstorm Test
```
PYMO > Brainstorm startup ideas using AI
```

Expected: PYMO suggests startup ideas

### Check Status
```
PYMO > status
```

Expected: Shows system status

---

## 📊 Three Terminals Required

To run PYMO properly, you need **3 Command Prompt windows open**:

1. **Terminal 1 - Ollama Server** (ALWAYS RUNNING)
   ```
   ollama serve
   ```

2. **Terminal 2 - PYMO OS** (YOUR INTERFACE)
   ```
   python main.py
   ```

3. **Terminal 3** (Optional - for other commands)

**Diagram:**
```
Terminal 1                Terminal 2
┌─────────────┐          ┌─────────────┐
│ ollama      │          │ PYMO        │
│ serve       │    ←→    │ main.py     │
│ (running)   │          │ (running)   │
└─────────────┘          └─────────────┘
```

---

## 🎯 Success Checklist

You've completed Phase 1 when:

- ✅ `python --version` shows Python 3.10+
- ✅ `ollama --version` shows version number
- ✅ `ollama list` shows llama2
- ✅ `ollama serve` starts server without errors
- ✅ `python local_ai/test_ollama.py` all tests pass
- ✅ `python main.py` starts without errors
- ✅ You can type prompts and get responses from PYMO

---

## 🆘 Troubleshooting

### "Python not recognized"

**Problem:** Command prompt says "python is not recognized"

**Solution:**
1. Reinstall Python from https://www.python.org/
2. **IMPORTANT:** Check "Add Python to PATH" box
3. Restart your computer
4. Try again

### "Ollama not recognized"

**Problem:** Command prompt says "ollama is not recognized"

**Solution:**
1. Restart your computer (installer needs time)
2. Try: `ollama --version`
3. If still fails, reinstall Ollama from https://ollama.ai/

### "Cannot connect to Ollama"

**Problem:** PYMO says "Cannot connect to Ollama"

**Solution:**
1. Make sure you have Ollama server running: `ollama serve`
2. Check that window is open and showing "Listening on 127.0.0.1:11434"
3. Restart Ollama server
4. Try PYMO again

### "llama2 model not found"

**Problem:** Tests say "llama2 not found"

**Solution:**
```bash
# Download the model
ollama pull llama2

# Wait 10-20 minutes for download to complete

# Verify
ollama list
```

### "Tests pass but main.py fails"

**Problem:** Test suite passes but PYMO won't start

**Solution:**
1. Make sure you're in PYMO_OS folder
2. Make sure all .py files are in correct locations
3. Make sure Ollama server is running
4. Check internet connection (first run needs connection)

### "PYMO responds very slowly"

**Problem:** First response takes 1-2 minutes

**Solution:**
This is NORMAL for first response!
- Llama2 takes time to load
- Subsequent responses are faster (30-60 seconds)
- Your computer specs affect speed
- More RAM = faster responses

### "PYMO gives empty responses"

**Problem:** PYMO doesn't respond to prompts

**Solution:**
1. Check Ollama server is running (should see output in Terminal 1)
2. Try a simpler prompt: "Hello"
3. Restart Ollama: stop Terminal 1, run `ollama serve` again
4. Check your internet connection
5. Restart your computer

---

## 📁 Final Folder Structure

After everything, your PYMO_OS folder should look like:

```
C:\Users\YourUsername\PYMO_OS\
├── .env                         ✓
├── .gitignore                   ✓
├── config.py                    ✓
├── main.py                      ✓
├── requirements.txt             ✓
├── README.md                    ✓
├── INSTALLATION_GUIDE.md        ✓
├── core/
│   ├── __init__.py             ✓
│   └── ai_router.py            ✓
├── local_ai/
│   ├── __init__.py             ✓
│   ├── ollama_client.py        ✓
│   └── test_ollama.py          ✓
├── gui/                        (empty for now)
├── data/                       (empty for now)
└── [other folders]/            (empty for now)
```

---

## 🎓 What You Learned

You just set up:
1. **Python** - Programming language for AI systems
2. **Ollama** - Local AI runtime
3. **Llama2** - AI model running on your computer
4. **PYMO OS** - AI application orchestration
5. **AI Router** - Intelligent task routing
6. **Testing** - Validation and diagnostics

---

## 🎉 Next Steps

Once Phase 1 is working:

1. **Explore PYMO** - Try different prompts
2. **Read the code** - Understand how it works
3. **Check README.md** - Full documentation
4. **Wait for Phase 2** - Enhanced routing, multiple models
5. **Join the community** - Share your setup

---

## 📞 Help Resources

1. **Ollama Docs:** https://github.com/ollama/ollama
2. **Python Docs:** https://docs.python.org/
3. **PYMO README:** See README.md
4. **This Guide:** You're reading it!

---

## ✨ Congratulations!

You've built the foundation for a JARVIS/FRIDAY-like AI system!

This is just the beginning. With Phase 1 working, you can now add:
- Voice control (Phase 3)
- Beautiful GUI (Phase 4)
- Screen understanding (Phase 5)
- PC automation (Phase 6)
- Memory system (Phase 7)
- Cloud AI (Phase 8)
- And so much more!

**Welcome to PYMO OS.** 🚀

---

*Generated: January 2024*
*PYMO OS Phase 1 Installation Guide*
*For Beginners*
