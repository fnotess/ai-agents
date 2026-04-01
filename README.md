# Reddit Research Agent 🤖

An intelligent agent that searches Reddit for discussions on any topic and provides a comprehensive summary with the most popular recommendations.

## Features

- 🔍 **Multi-subreddit Search**: Search across multiple subreddits or all of Reddit
- 📊 **Comment Extraction**: Automatically extracts top comments from relevant posts
- 💡 **Theme Analysis**: Identifies common themes and keywords in discussions
- 😊 **Sentiment Analysis**: Determines overall positive/negative sentiment
- ⭐ **Recommendation Extraction**: Identifies and ranks popular recommendations
- 🤖 **AI Summaries**: Optional AI-powered narrative summaries (requires API key)
- 📋 **Formatted Reports**: Beautiful formatted output with all insights

## Setup

### 1. Install Dependencies

```bash
# Activate your virtual environment
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Set Up Reddit API Credentials

1. Go to https://www.reddit.com/prefs/apps
2. Click "Create an application" at the bottom
3. Choose "script" as the app type
4. Fill in the name and description
5. Accept the terms and create the app
6. You'll get:
   - **Client ID** (under the app name)
   - **Client Secret** (click "edit")

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and add your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your Reddit API credentials:

```
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_client_secret_here
REDDIT_USER_AGENT=RedditResearchAgent/1.0
```

### 4. (Optional) Add AI API Key

For AI-powered summaries, add your Anthropic or OpenAI API key:

```
ANTHROPIC_API_KEY=your_anthropic_key_here
```

## Usage

### From Command Line

```bash
# Search for a topic
python reddit_agent.py "best whey protein flavors"

# Or with multiple words
python reddit_agent.py best supplement to take before bed
```

### Interactive Mode

```bash
python reddit_agent.py
# Then enter your query when prompted
```

### In Python Code

```python
from reddit_agent import RedditResearchAgent

# Initialize agent
agent = RedditResearchAgent()

# Search Reddit
results = agent.search_reddit(
    query="best whey protein",
    subreddits=["fitness", "bodybuilding", "nutrition"],  # Optional
    limit=5  # Posts per subreddit
)

# Summarize
summary = agent.summarize_results(use_ai=True)  # Set to True for AI summary

# Print report
agent.print_report(summary)
```

## Example Output

```
======================================================================
📋 REDDIT RESEARCH SUMMARY
======================================================================

📊 Overview:
   Total Posts Analyzed: 15

🏆 Top Posts:
   1. Best whey protein brands 2024...
      r/fitness | Score: 1250 | Comments: 45
      URL: https://reddit.com/r/fitness/...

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
   ...
```

## Output Files

Results are saved as JSON files:
- `reddit_search_your_query.json` - Contains all posts, comments, and summary

## API Rate Limits

Reddit's API has rate limits (typically 60 requests per minute for authenticated users). The agent is designed to respect these limits automatically.

## Troubleshooting

### "REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET environment variables are required"
- Make sure you've created a `.env` file with your Reddit API credentials
- Check that the credentials are correct from https://www.reddit.com/prefs/apps

### No results found
- Try a different query or specific subreddits
- Make sure your internet connection is working
- Check if the subreddit name is spelled correctly

### Rate limit errors
- Wait a few minutes before making another request
- The agent automatically handles rate limiting

## Performance Tips

- **Specific subreddits**: Searching specific subreddits is faster than searching r/all
- **Relevant keywords**: Use more specific keywords for better results
- **Limit parameter**: Reduce the `limit` parameter if you want faster results

## Limitations

- Reddit API doesn't show all historical comments (limited to recent posts)
- Some subreddits may be private or restricted
- Deleted/removed comments are skipped
- Sentiment analysis is basic (keyword-based)

## Future Enhancements

- [ ] Machine learning-based sentiment analysis
- [ ] Named entity recognition for better recommendations
- [ ] Support for historical data analysis
- [ ] Web interface
- [ ] Export to PDF/Excel
- [ ] More sophisticated AI summaries with cost optimization

## License

MIT

## Support

For issues or questions, open an issue in the repository.
