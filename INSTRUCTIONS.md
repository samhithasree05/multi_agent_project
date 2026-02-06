# Installation and Running Instructions

## 📋 System Requirements

- **Operating System**: Windows 10/11, macOS, or Linux
- **Python**: Version 3.8 or higher
- **Disk Space**: At least 4GB free (for AI model)
- **RAM**: Minimum 8GB recommended
- **Internet**: Required for initial setup

---

## 🔧 Step-by-Step Installation

### Step 1: Verify Python Installation

Open Command Prompt (Windows) or Terminal (Mac/Linux) and type:

```bash
python --version
```

**Expected Output**: `Python 3.8.x` or higher

**If Python is not installed:**
- Windows: Download from [python.org](https://python.org/downloads)
- Mac: `brew install python` or download from python.org
- Linux: `sudo apt install python3 python3-pip`

---

### Step 2: Download the Project

**Option A - If you have Git:**
```bash
git clone <repository-url>
cd multi-agent-project
```

**Option B - Manual Download:**
1. Download the project ZIP file
2. Extract to a folder on your Desktop
3. Open Command Prompt/Terminal
4. Navigate to the folder:
   ```bash
   cd Desktop/multi-agent-project
   ```

---

### Step 3: Install Ollama (AI Runtime)

1. Go to **https://ollama.com**
2. Click the **Download** button
3. Install Ollama on your system
4. **Verify installation** - open a new terminal and type:
   ```bash
   ollama --version
   ```

---

### Step 4: Download the AI Model

In your terminal, run:

```bash
ollama pull llama3.2:3b
```

**This will download approximately 2GB. Wait for it to complete.**

You should see "success" when done.

**Verify the model** is downloaded:
```bash
ollama list
```

You should see `llama3.2:3b` in the list.

---

### Step 5: Install Python Dependencies

Make sure you're in the `multi-agent-project` folder, then run:

```bash
pip install -r requirements.txt
```

**Wait for installation to complete.**

You should see messages like:
```
Successfully installed langchain-x.x.x
Successfully installed langchain-ollama-x.x.x
...
```

---

## ▶️ Running the Project

### Running Demo 1: Basic Multi-Agent System

```bash
python my_first_agent.py
```

**What this does:**
- Runs a simple 2-agent demonstration
- Agent 1 researches AI in healthcare
- Agent 2 summarizes the research
- Takes about 10-30 seconds to complete

**Expected Output:**
```
🤖 Testing FREE Multi-Agent System...
==================================================

📚 Agent 1 (Researcher) is thinking...
Research: [AI healthcare benefits...]

✍️ Agent 2 (Summarizer) is thinking...
Summary: [One sentence summary...]

==================================================
✅ Multi-agent system completed!
```

---

### Running Demo 2: Customer Support System

```bash
python customer_support.py
```

**What this does:**
- Starts an interactive customer support agent
- You can type customer problems
- The system will classify, resolve, and quality-check

**How to use:**
1. Wait for the prompt: `💬 Enter customer problem:`
2. Type a customer issue (examples below)
3. Press Enter
4. Watch the agents work
5. Type another problem or `quit` to exit

**Example problems to try:**
```
I can't log into my account
I was charged twice for my subscription
The app keeps crashing when I upload photos
How do I cancel my subscription?
I forgot my password
```

---

## 🐛 Troubleshooting

### Problem: "python: command not found"
**Solution**: Use `python3` instead:
```bash
python3 my_first_agent.py
```

### Problem: "No module named 'langchain_ollama'"
**Solution**: Install the package:
```bash
pip install langchain-ollama
```

### Problem: "Connection refused" or Ollama errors
**Solution**: Make sure Ollama is running:
```bash
ollama serve
```
Leave this running in one terminal, then open a new terminal to run the project.

### Problem: Very slow responses
**Solution**: 
- The first run is always slower (model loading)
- Make sure you're using `llama3.2:3b` (smaller/faster model)
- Close other heavy applications

### Problem: Model not found
**Solution**: Download the model again:
```bash
ollama pull llama3.2:3b
```

---

## ⚡ Quick Start (Summary)

For those who already have everything installed:

```bash
# 1. Navigate to project
cd multi-agent-project

# 2. Install dependencies (first time only)
pip install -r requirements.txt

# 3. Run basic demo
python my_first_agent.py

# 4. Run customer support system
python customer_support.py
```

---

## 🛑 Stopping the Program

- **During execution**: Press `Ctrl + C`
- **In interactive mode**: Type `quit` and press Enter

---

## 📊 What to Expect

### Execution Time:
- **First run**: 30-60 seconds (model loading)
- **Subsequent runs**: 10-30 seconds per query

### Resource Usage:
- **RAM**: 2-4GB while running
- **CPU**: Moderate usage during generation

---

## ✅ Verification Checklist

Before running, make sure:
- [ ] Python 3.8+ is installed (`python --version`)
- [ ] Ollama is installed (`ollama --version`)
- [ ] AI model is downloaded (`ollama list` shows llama3.2:3b)
- [ ] Python packages are installed (no errors when running)
- [ ] You're in the correct directory (`multi-agent-project`)

---

## 📞 Getting Help

If you encounter issues:

1. Check the Troubleshooting section above
2. Make sure all installation steps were completed
3. Verify Ollama is running: `ollama serve`
4. Try restarting your terminal

---

## 🎯 Next Steps

After successfully running the demos:

1. Modify the code to test different queries
2. Add your own customer support scenarios
3. Experiment with different agent prompts
4. Check the code comments to understand how it works

---

**Last Updated**: February 2026
