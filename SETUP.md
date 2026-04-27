# Setup Instructions

## Prerequisites
- Python 3.8 or higher
- Anthropic API key (get one at https://console.anthropic.com/)

## Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/Nishan-3/applied-ai-system-project.git
cd applied-ai-system-project
```

### 2. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up API Key
You have two options:

**Option A: Environment Variable (Recommended)**
```bash
# On Windows (Command Prompt):
set ANTHROPIC_API_KEY=your_api_key_here

# On Windows (PowerShell):
$env:ANTHROPIC_API_KEY="your_api_key_here"

# On macOS/Linux:
export ANTHROPIC_API_KEY=your_api_key_here
```

**Option B: Pass directly in code**
Modify `app.py` to include your API key:
```python
assistant = StudyAssistant(api_key="your_api_key_here")
```

### 5. Verify Installation
```bash
python app.py
```

You should see:
```
============================================================
Smart Study Assistant - RAG Enhanced AI System
============================================================

✓ Study Assistant initialized successfully
✓ Loaded 3 documents from knowledge base
```

### 6. Run Tests
```bash
python test_system.py
```

## Directory Structure
```
applied-ai-system-project/
├── app.py                    # Main application
├── test_system.py            # Testing suite
├── requirements.txt          # Dependencies
├── SETUP.md                  # This file
├── README.md                 # Project documentation
├── assets/                   # Architecture diagrams
├── knowledge_base/           # Study materials (RAG documents)
│   ├── machine_learning_basics.txt
│   ├── neural_networks.txt
│   └── data_science_fundamentals.txt
└── logs/                     # Application and test logs
    ├── study_assistant.log
    ├── conversation_history.json
    └── test_results.json
```

## Adding Your Own Study Materials

1. Create `.txt` files in the `knowledge_base/` folder
2. Name them descriptively (e.g., `python_programming.txt`)
3. Add your study content
4. Restart the application

The system will automatically load and index your documents!

## Troubleshooting

### "ANTHROPIC_API_KEY not found"
- Make sure you've set the environment variable
- Check that you're in the correct terminal/shell session
- Verify the key is valid at https://console.anthropic.com/

### "No module named 'anthropic'"
- Run `pip install -r requirements.txt` again
- Make sure you're in the virtual environment (if using one)

### "No documents loaded"
- Check that `.txt` files exist in `knowledge_base/` folder
- Verify file permissions
- Check logs in `logs/study_assistant.log`

## Next Steps

1. Run the demo: `python app.py`
2. Run tests: `python test_system.py`
3. Add your study materials to `knowledge_base/`
4. Experiment with different queries
5. Review logs to see how the system works

For questions or issues, check the README.md or review the code comments.
