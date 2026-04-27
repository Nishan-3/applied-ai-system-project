# Quick Reference Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Setup
```bash
git clone https://github.com/Nishan-3/applied-ai-system-project.git
cd applied-ai-system-project
pip install -r requirements.txt
```

### Step 2: Run Demo (No API Key Needed)
```bash
python demo.py
```

### Step 3: Run Tests
```bash
python test_system.py
```

### Step 4: Set API Key (For Production)
```bash
# Windows:
set ANTHROPIC_API_KEY=your_key_here

# Mac/Linux:
export ANTHROPIC_API_KEY=your_key_here
```

### Step 5: Run Full Application
```bash
python app.py
```

---

## 📁 File Overview

| File | Purpose |
|------|---------|
| `app.py` | Main application with RAG system |
| `demo.py` | Demo version (works without API key) |
| `test_system.py` | Automated testing suite |
| `requirements.txt` | Python dependencies |
| `README.md` | Complete documentation |
| `SETUP.md` | Detailed setup instructions |
| `knowledge_base/*.txt` | Study materials for RAG |
| `logs/` | Generated logs and history |
| `assets/` | Architecture diagrams |

---

## 🎯 Key Features

✅ **RAG** - Retrieves from knowledge base before answering  
✅ **Confidence Scoring** - Every response includes 0.0-1.0 score  
✅ **Safety Guardrails** - Blocks harmful queries  
✅ **Comprehensive Logging** - All interactions tracked  
✅ **Automated Testing** - 10 tests validate reliability  

---

## 🧪 Testing Checklist

Before submitting, verify:

- [ ] `python test_system.py` shows 100% pass rate
- [ ] `python demo.py` runs without errors
- [ ] README.md has your Loom video link
- [ ] Architecture diagram generated and in `assets/`
- [ ] All files committed to GitHub
- [ ] Repository is public

---

## 📹 Creating Your Video

1. Go to [loom.com](https://www.loom.com)
2. Click "Get Loom for Free"
3. Install desktop app
4. Click "Start Recording"
5. Show:
   - Run `python demo.py` (2 min)
   - Run `python test_system.py` (1 min)
   - Show code structure (1 min)
   - Explain RAG feature (1 min)
   - Show logs (30 sec)
6. Click "Stop" and copy share link
7. Paste link in README.md

**Keep it 5-7 minutes total!**

---

## 🎓 Grading Checklist

### Required (21 points)
- [x] Extends Module 1-3 project
- [x] Includes advanced AI feature (RAG)
- [x] System architecture diagram
- [x] Complete README with all sections
- [x] Setup instructions work
- [x] 2-3 sample interactions shown
- [x] Design decisions explained
- [x] Testing/reliability demonstrated
- [x] Reflection section complete
- [x] Loom video walkthrough

### Stretch Features (Optional, +8 points)
- [ ] RAG Enhancement (+2)
- [ ] Agentic Workflow (+2)
- [ ] Fine-tuning/Specialization (+2)
- [ ] Test Harness (+2) ✓ **Already included!**

---

## 💡 Tips for Success

**DO:**
- ✅ Test everything before submitting
- ✅ Make video clear and well-paced
- ✅ Show confidence scores and RAG in action
- ✅ Explain WHY you made design choices
- ✅ Be honest about limitations

**DON'T:**
- ❌ Leave placeholder text in README
- ❌ Forget to add Loom video link
- ❌ Skip the reflection section
- ❌ Make video longer than 7 minutes
- ❌ Assume code works without testing

---

## 🆘 Troubleshooting

**"ModuleNotFoundError: No module named 'anthropic'"**
- Run: `pip install -r requirements.txt`

**"ANTHROPIC_API_KEY not found"**
- Use `demo.py` instead of `app.py` for testing
- Or set environment variable (see Step 4 above)

**"No documents loaded"**
- Check `knowledge_base/` folder has `.txt` files
- Files should be plain text, not Word docs

**"Tests failing"**
- Check Python version: `python --version` (need 3.8+)
- Reinstall dependencies: `pip install -r requirements.txt`

---

## 📞 Final Checklist Before Submission

1. [ ] README.md complete with Loom link
2. [ ] All code files present
3. [ ] Tests pass (100%)
4. [ ] Demo runs successfully
5. [ ] Architecture diagram created
6. [ ] Repository public on GitHub
7. [ ] Video uploaded to Loom
8. [ ] Video shows all required features
9. [ ] Reflection section thoughtful and honest
10. [ ] GitHub repo link works

**You're ready to submit! 🎉**
