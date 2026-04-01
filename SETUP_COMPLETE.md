# 🤖 Reddit Research Agent - Complete Setup

Your Reddit Research Agent is now ready to use! Here's everything you need to know:

## 📦 What You Have

### Main Files:
- **`reddit_agent.py`** - The core agent that scrapes Reddit and summarizes discussions
- **`cli.py`** - Command-line interface with advanced options
- **`example_usage.py`** - Python examples showing how to use the agent
- **`.env`** - Configuration file for API credentials (YOU NEED TO ADD CREDENTIALS HERE)
- **`requirements.txt`** - All Python dependencies (already installed)

### Documentation:
- **`README.md`** - Detailed documentation
- **`QUICKSTART.sh`** - Quick start guide

## 🚀 Getting Started in 3 Steps

### Step 1: Get Reddit API Credentials (2 minutes)

1. Visit: **https://www.reddit.com/prefs/apps**
2. Scroll to bottom and click **"Create an app"**
3. Fill in:
   - Name: `Reddit Research Agent` (or any name)
   - App type: Select **"script"**
   - Description: `Personal research tool`
4. Click **"Create app"**
5. You'll see two values:
   - **Personal use script** = Your `REDDIT_CLIENT_ID`
   - **Secret** (click "edit") = Your `REDDIT_CLIENT_SECRET`

### Step 2: Add Credentials to `.env`

Edit `.env` file and add:
```
REDDIT_CLIENT_ID=paste_your_client_id_here
REDDIT_CLIENT_SECRET=paste_your_client_secret_here
REDDIT_USER_AGENT=RedditResearchAgent/1.0
```

### Step 3: Run Your First Search!

```bash
# Activate the virtual environment
source .venv/bin/activate

# Run a simple search
python reddit_agent.py "best whey protein flavors"

# Or use interactive mode
python reddit_agent.py
```

## 💡 Usage Examples

### Example 1: Simple Search
```bash
python reddit_agent.py "best supplements for muscle growth"
```

### Example 2: Search Specific Subreddits
```bash
python cli.py "best pre-workout" -s fitness,bodybuilding,gym
```

### Example 3: Get More Posts & JSON Output
```bash
python cli.py "creatine monohydrate" -l 10 -j
```

### Example 4: Save Results to File
```bash
python cli.py "protein powder" -l 5 -o results.json
```

### Example 5: Use in Python Code
```python
from reddit_agent import RedditResearchAgent

agent = RedditResearchAgent()
results = agent.search_reddit(
    query="best gym workouts",
    subreddits=["fitness", "bodybuilding"],
    limit=5
)
summary = agent.summarize_results(use_ai=False)
agent.print_report(summary)
```

## 📊 What the Agent Does

For any query, the agent will:

1. **🔍 Search Reddit** across subreddits/r/all
2. **📥 Extract Comments** from top posts
3. **📊 Analyze Themes** - identifies common keywords
4. **💬 Extract Recommendations** - finds what people mention most
5. **😊 Sentiment Analysis** - determines if discussions are positive/negative
6. **📋 Rank Posts** - shows top discussions by upvotes
7. **📈 Generate Summary** - creates a consolidated report

### Output Example:
```
======================================================================
📋 REDDIT RESEARCH SUMMARY
======================================================================

📊 Overview:
   Total Posts Analyzed: 15

🏆 Top Posts:
   1. Best whey protein brands 2024...
      r/fitness | Score: 1250 | Comments: 45

💡 Top Themes:
   - protein: 42 mentions
   - taste: 38 mentions
   - quality: 35 mentions

😊 Sentiment Analysis:
   Positive: 120 | Negative: 8
   Overall: POSITIVE

⭐ Popular Recommendations:
   1. Optimum Nutrition Gold Standard (28 mentions)
   2. Myprotein Impact Whey (22 mentions)
   3. Isopure Zero Carb (18 mentions)
```

## 🔧 Command Line Options

```bash
python cli.py QUERY [OPTIONS]

Options:
  -s, --subreddits TEXT    Comma-separated subreddits (e.g., "fitness,nutrition")
  -l, --limit INTEGER      Posts per subreddit (default: 5)
  -ai, --use-ai            Enable AI summarization (requires API key)
  -j, --json               Output as JSON instead of formatted report
  -o, --output FILE        Save results to file
  -h, --help               Show help message
```

## 🤖 Optional: AI-Powered Summaries

For more intelligent narrative summaries, get an Anthropic API key:

1. Go to: https://console.anthropic.com/
2. Create account and get API key
3. Add to `.env`:
   ```
   ANTHROPIC_API_KEY=your_key_here
   ```
4. Run with AI enabled:
   ```bash
   python cli.py "your query" --use-ai
   ```

## 📁 Project Structure

```
ai-agents/
├── reddit_agent.py           # Main agent class
├── cli.py                    # Command-line interface  
├── example_usage.py          # Python examples
├── test_setup.py            # Setup verification
├── requirements.txt         # Python dependencies
├── .env                     # Your credentials (UPDATE THIS!)
├── .env.example            # Credentials template
├── README.md               # Full documentation
└── QUICKSTART.sh           # Quick start guide
```

## ⚙️ How It Works Behind the Scenes

1. **PRAW Library**: Uses Reddit's official API wrapper to search posts
2. **Comment Extraction**: Automatically fetches top comments from relevant posts
3. **NLP Processing**: Analyzes text for themes, sentiment, and recommendations
4. **Ranking Algorithm**: Scores posts and recommendations by frequency and upvotes
5. **Report Generation**: Creates formatted output with all insights

## 🔐 Privacy & Rate Limits

- ✅ Your queries are sent to Reddit (public data only)
- ✅ No personal data is collected
- ✅ Rate limited to ~60 requests/minute (plenty for normal use)
- ✅ Results are saved locally on your machine

## 🐛 Troubleshooting

### "REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET not found"
→ Edit `.env` file and add your credentials

### "No posts found"
→ Try a more specific query or different subreddits

### "ModuleNotFoundError: No module named 'praw'"
→ Make sure you ran: `pip install -r requirements.txt`
→ Make sure you activated venv: `source .venv/bin/activate`

### Slow performance
→ Reduce the `-l` limit value
→ Specify smaller set of subreddits with `-s`

## 💾 Output Files

After each search, results are automatically saved as:
```
reddit_search_your_query.json
```

This JSON file contains:
- All posts found
- All comments extracted
- Complete analysis
- Recommendations
- Sentiment scores

## 📚 Next Steps

1. ✅ Get Reddit API credentials
2. ✅ Update `.env` file
3. ✅ Run your first search!
4. 🎯 Try different queries
5. 📊 Explore the JSON output
6. 🤖 (Optional) Add AI API key for smarter summaries

## 🎓 Learning Resources

- Reddit API Docs: https://www.reddit.com/dev/api
- PRAW Documentation: https://praw.readthedocs.io/
- Anthropic Claude API: https://console.anthropic.com/

## 📞 Support

- Check README.md for detailed documentation
- Look at example_usage.py for code examples
- Review --help output: `python cli.py --help`

---

**Enjoy! Your agent is ready to research Reddit like never before! 🚀**
