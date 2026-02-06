# Multi-Agent Customer Support System

An AI-powered customer support system that uses multiple specialized agents to automatically classify, resolve, and quality-check customer support tickets.

## 🎯 Project Overview

This project demonstrates a multi-agent system where different AI agents collaborate to handle customer support tickets:

- **Classifier Agent**: Categorizes tickets (Technical/Billing/Account) and assigns priority
- **Resolver Agent**: Attempts to provide solutions to customer problems
- **Quality Checker Agent**: Reviews proposed solutions for accuracy and completeness
- **Escalation Agent**: Handles complex cases requiring human intervention

## 🛠️ Technologies Used

- **Python 3.12+**
- **LangChain**: Framework for building LLM applications
- **Ollama**: Local AI model runtime (free alternative to cloud APIs)
- **Llama 3.2**: Open-source language model

## 📋 Prerequisites

Before running this project, ensure you have:

- Python 3.8 or higher installed
- At least 4GB of free disk space (for AI model)
- Windows, Mac, or Linux operating system

## 🚀 Quick Start

See **INSTRUCTIONS.md** for detailed step-by-step installation and running instructions.

**Quick summary:**

```bash
# 1. Install Ollama from https://ollama.com
# 2. Download the AI model
ollama pull llama3.2:3b

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Run the basic demo
python my_first_agent.py

# 5. Run the customer support system
python customer_support.py
```

## 📁 Project Structure

```
multi-agent-project/
│
├── my_first_agent.py          # Simple 2-agent demonstration
├── customer_support.py        # Interactive customer support system
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── INSTRUCTIONS.md            # Detailed setup instructions
```

## 🔧 How It Works

### Agent Workflow

```
Customer Query
      ↓
[Classifier Agent] → Categorizes & Prioritizes
      ↓
[Resolver Agent] → Finds Solution
      ↓
[Quality Checker] → Validates Solution
      ↓
[Escalation Agent] → (If needed) Prepares for human review
```

### Example Output

```
🏷️ CLASSIFIER AGENT analyzing ticket...
CATEGORY: TECHNICAL
PRIORITY: HIGH
REASON: Login issues affect user access

🔧 RESOLVER AGENT finding solution...
[Solution provided...]

✅ QUALITY CHECKER reviewing solution...
APPROVED: Solution addresses the core issue
```

## 🎓 What I Learned

- Building multi-agent AI systems
- Integrating LangChain with local AI models
- Designing agent workflows and communication
- Handling different types of customer support scenarios
- Using Ollama for free, local AI inference

## 🚧 Current Limitations

- Responses depend on AI model quality
- No persistent storage (tickets aren't saved)
- Terminal-only interface (no web UI)
- Limited error handling
- Works only while Ollama is running

## 🔮 Future Improvements

- [ ] Add web interface using Flask/Streamlit
- [ ] Implement database for ticket history
- [ ] Add user authentication
- [ ] Deploy to cloud platform
- [ ] Add more sophisticated agent routing with LangGraph
- [ ] Implement feedback loop for continuous improvement

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests!

---

**Note**: This project uses local AI models through Ollama, making it completely free to run without requiring API keys or cloud services.

For detailed installation and running instructions, please see **INSTRUCTIONS.md**.
