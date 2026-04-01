# 📑 FILE INDEX & QUICK REFERENCE

## 🎯 START HERE

**→ Read First:** `START_HERE.md` or `FINAL_SUMMARY.md`

Both have everything you need to get started in 5 minutes.

---

## 📚 Documentation Files (Read These)

| File | Purpose | Time to Read |
|------|---------|--------------|
| **START_HERE.md** | Quick overview + how to use | 5 min |
| **FINAL_SUMMARY.md** | Complete summary + examples | 5 min |
| **README.md** | Full technical documentation | 15 min |
| **SETUP_COMPLETE.md** | Step-by-step setup guide | 3 min |
| **QUICKSTART.sh** | Command reference | 2 min |

**→ Recommendation: Read START_HERE.md first!**

---

## 💻 Code Files (The Agent Itself)

### Core Files

| File | Purpose | Use When |
|------|---------|----------|
| **reddit_agent.py** | Main agent (500+ lines) | Use as Python module or CLI |
| **cli.py** | Command-line interface | Advanced searches from terminal |
| **example_usage.py** | Code examples | Learning how to use in Python |

### Utility Files

| File | Purpose | Use When |
|------|---------|----------|
| **tips_and_tricks.py** | Advanced patterns & examples | Want advanced usage ideas |
| **verify_setup.py** | Setup checker | Verify all files created correctly |
| **test_setup.py** | Import tester | Check if packages installed |

---

## ⚙️ Configuration Files (Update These)

| File | Purpose | Action |
|------|---------|--------|
| **.env** | Your Reddit credentials | **UPDATE THIS WITH YOUR KEYS** |
| **.env.example** | Credentials template | Reference only |
| **requirements.txt** | Python dependencies | Already installed, don't edit |
| **.gitignore** | Git protection | Protects .env from being uploaded |

**⚠️ IMPORTANT: Update .env with your Reddit API credentials!**

---

## 🚀 How to Use (Quick Reference)

### Option 1: No Coding (Command Line)
```bash
# Simple search
python reddit_agent.py "what you want to research"

# Advanced search
python cli.py "topic" -s fitness,bodybuilding -l 10 -o results.json
```

### Option 2: With Python Code
```python
from reddit_agent import RedditResearchAgent

agent = RedditResearchAgent()
results = agent.search_reddit("your query", limit=5)
summary = agent.summarize_results()
agent.print_report(summary)
```

### Option 3: See Examples
```bash
# Edit example_usage.py to uncomment examples
# Then run:
python example_usage.py
```

---

## 📊 What Each Script Does

### reddit_agent.py
```
Main Features:
✅ Searches Reddit for posts
✅ Extracts comments automatically
✅ Analyzes themes & keywords
✅ Ranks recommendations
✅ Generates beautiful reports
✅ Exports JSON data

Usage:
  python reddit_agent.py "your search query"
  (or import as module in Python)
```

### cli.py
```
Command-Line Options:
✅ Query searching
✅ Select specific subreddits
✅ Set result limit
✅ AI summarization (optional)
✅ JSON output
✅ Save to file

Usage:
  python cli.py "query" -s sub1,sub2 -l 10 -o results.json
```

### example_usage.py
```
Includes Examples For:
✅ Basic search
✅ Specific subreddits
✅ AI summaries
✅ Batch queries
✅ Comparing topics

Just uncomment a function and run!
```

### tips_and_tricks.py
```
Advanced Patterns:
✅ Batch research
✅ Deep dives
✅ Comparing subreddits
✅ Finding hidden gems
✅ Trend tracking
✅ Sentiment analysis

Read the code for advanced ideas!
```

---

## 🎯 Common Tasks & Files

### "I want to search for a supplement"
```
1. Read: START_HERE.md
2. Run: python reddit_agent.py "best whey protein"
3. Review: Beautiful report printed
```

### "I want to search specific subreddits only"
```
1. Use: python cli.py "query" -s fitness,bodybuilding
2. Reference: README.md for more options
```

### "I want to save results to file"
```
1. Use: python cli.py "query" -o results.json
2. Open: results.json in your editor/spreadsheet
```

### "I want to use it in my Python code"
```
1. Read: example_usage.py
2. Import: from reddit_agent import RedditResearchAgent
3. Use: agent.search_reddit() and agent.summarize_results()
```

### "I'm stuck, need help"
```
1. Check: SETUP_COMPLETE.md
2. Try: verify_setup.py
3. Read: README.md troubleshooting section
```

---

## 🔄 Typical Workflow

```
Step 1: Setup (One-time)
  ├─ Read: START_HERE.md
  ├─ Get: Reddit API credentials
  ├─ Edit: .env file with credentials
  └─ Test: python reddit_agent.py "test search"

Step 2: First Research
  ├─ Run: python reddit_agent.py "your question"
  ├─ Read: Beautiful report generated
  └─ Save: Results auto-saved as JSON

Step 3: Deeper Research
  ├─ Use: python cli.py "query" -s fitness,bodybuilding -l 15
  ├─ Try: Different subreddits
  └─ Export: -o filename.json

Step 4: Analysis
  ├─ Open: JSON file with your spreadsheet app
  ├─ Compare: Different searches
  └─ Share: Results with others
```

---

## 📋 File Organization

```
ai-agents/
│
├─ GETTING STARTED (Read These First)
│  ├─ START_HERE.md          ⭐ Read first!
│  ├─ FINAL_SUMMARY.md       ⭐ Also great!
│  └─ SETUP_COMPLETE.md
│
├─ DOCUMENTATION
│  ├─ README.md              (Complete docs)
│  ├─ QUICKSTART.sh          (Command reference)
│  └─ this file (INDEX)
│
├─ CODE TO RUN
│  ├─ reddit_agent.py        (Main agent)
│  ├─ cli.py                 (Command-line)
│  ├─ example_usage.py       (Examples)
│  └─ tips_and_tricks.py     (Advanced)
│
├─ SETUP & CONFIG
│  ├─ .env                   (YOUR CREDENTIALS)
│  ├─ .env.example           (Template)
│  ├─ requirements.txt       (Dependencies)
│  └─ .gitignore            (Protection)
│
└─ VERIFICATION
   ├─ verify_setup.py        (Check setup)
   └─ test_setup.py          (Test imports)
```

---

## ⏱️ Time Guide

| Task | Time | Files to Use |
|------|------|--------------|
| Setup | 5 min | START_HERE.md + .env |
| First search | 1 min | reddit_agent.py |
| Learn command-line | 5 min | README.md + cli.py |
| Learn Python API | 10 min | example_usage.py |
| Advanced usage | 20 min | tips_and_tricks.py |

---

## 🎓 Learning Order

**Beginner:**
1. START_HERE.md (overview)
2. .env (add credentials)
3. `python reddit_agent.py "test"`

**Intermediate:**
1. README.md (full docs)
2. QUICKSTART.sh (commands)
3. `python cli.py "topic" -s subs -l 10`

**Advanced:**
1. tips_and_tricks.py (patterns)
2. example_usage.py (Python API)
3. reddit_agent.py source code

---

## 🆘 Troubleshooting Guide

| Problem | Solution | File |
|---------|----------|------|
| "Credentials not found" | Update .env | README.md |
| "No posts found" | Try different query | README.md |
| "Module not found" | Install packages | SETUP_COMPLETE.md |
| "How do I use this?" | Read START_HERE.md | START_HERE.md |
| "Show me examples" | See example_usage.py | example_usage.py |
| "Advanced usage" | Read tips_and_tricks.py | tips_and_tricks.py |

---

## 🎯 File Decision Tree

```
Do you want to...

├─ Get started quickly?
│  └─ Read: START_HERE.md
│
├─ Use from command line?
│  ├─ Simple: python reddit_agent.py "query"
│  └─ Advanced: python cli.py "query" [options]
│     └─ Reference: QUICKSTART.sh
│
├─ Use in Python code?
│  ├─ See examples: example_usage.py
│  ├─ Understand API: README.md
│  └─ Advanced patterns: tips_and_tricks.py
│
├─ Set up the project?
│  ├─ Initial setup: START_HERE.md + .env
│  └─ Troubleshoot: SETUP_COMPLETE.md
│
├─ Debug issues?
│  ├─ Verify setup: python verify_setup.py
│  ├─ Test imports: python test_setup.py
│  └─ Check docs: README.md troubleshooting
│
└─ Learn advanced techniques?
   ├─ Patterns: tips_and_tricks.py
   ├─ Examples: example_usage.py
   └─ Source code: reddit_agent.py
```

---

## 📞 Quick Links

- **Getting Started:** START_HERE.md
- **Full Documentation:** README.md
- **Step by Step:** SETUP_COMPLETE.md
- **Command Reference:** QUICKSTART.sh
- **Code Examples:** example_usage.py
- **Advanced Patterns:** tips_and_tricks.py
- **Verify Setup:** python verify_setup.py

---

## ✅ Checklist

Before you start:
- [ ] Read START_HERE.md
- [ ] Get Reddit API credentials
- [ ] Update .env file
- [ ] Run: `python reddit_agent.py "test"`
- [ ] Review the beautiful report!
- [ ] Try more searches

Before sharing code:
- [ ] Never commit .env file (it's in .gitignore)
- [ ] Share .env.example instead
- [ ] JSON results can be shared freely
- [ ] Document your search queries

---

**Everything is ready! Pick a file above and get started! 🚀**

*Need help? Files are organized and clearly labeled!*
