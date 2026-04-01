#!/usr/bin/env python3
"""
Tips & Tricks for Reddit Research Agent
Advanced usage patterns and examples
"""

# =============================================================================
# TIP 1: Finding the Best Supplements (Your Use Case)
# =============================================================================

def research_supplements():
    """
    Example: Research best whey protein and flavors
    This is exactly what you wanted to do!
    """
    from reddit_agent import RedditResearchAgent

    # Create agent
    agent = RedditResearchAgent()

    # Search for whey protein reviews
    results = agent.search_reddit(
        query="best whey protein flavors",
        subreddits=["fitness", "bodybuilding", "nutrition", "gym", "supplements"],
        limit=5
    )

    # Analyze the results
    summary = agent.summarize_results(use_ai=False)

    # Print beautiful report
    agent.print_report(summary)

    # 💡 The most popular recommendations will show up in:
    # ⭐ Popular Recommendations section
    # This shows what people liked most!


# =============================================================================
# TIP 2: Batch Research Multiple Related Topics
# =============================================================================

def research_supplementstack():
    """
    Compare multiple supplements at once
    """
    from reddit_agent import RedditResearchAgent

    supplements = {
        "whey protein": ["fitness", "nutrition"],
        "creatine monohydrate": ["fitness", "bodybuilding"],
        "beta-alanine": ["fitness", "bodybuilding", "gym"],
        "BCAAs": ["fitness", "bodybuilding"],
    }

    all_results = {}

    agent = RedditResearchAgent()

    for supplement, subs in supplements.items():
        print(f"\n🔬 Researching: {supplement}")
        results = agent.search_reddit(
            query=supplement,
            subreddits=subs,
            limit=3
        )
        summary = agent.summarize_results()
        all_results[supplement] = summary

    # Now you can compare all supplements!
    print("\n\n📊 COMPARISON:")
    for supplement, summary in all_results.items():
        top_rec = summary['popular_recommendations'][0] if summary['popular_recommendations'] else None
        sentiment = summary['sentiment_analysis']['overall_sentiment']
        print(f"  • {supplement}: {sentiment.upper()} | Top pick: {top_rec}")


# =============================================================================
# TIP 3: Deep Dive into Specific Subreddit
# =============================================================================

def expert_opinions():
    """
    Search only expert/dedicated subreddits for deeper insights
    """
    from reddit_agent import RedditResearchAgent

    # Search only r/fitness and r/bodybuilding experts
    agent = RedditResearchAgent()

    results = agent.search_reddit(
        query="best whey protein for muscle gain",
        subreddits=["fitness", "bodybuilding"],  # Expert communities
        limit=10  # Get more posts from experts
    )

    summary = agent.summarize_results()
    agent.print_report(summary)


# =============================================================================
# TIP 4: Track Trends Over Different Searches
# =============================================================================

def track_product_mentions():
    """
    See if specific brands/products are consistently mentioned
    """
    from reddit_agent import RedditResearchAgent
    import json

    queries = [
        "best whey protein",
        "whey protein brands",
        "quality protein powder",
    ]

    agent = RedditResearchAgent()

    # Track all recommendations across queries
    all_recommendations = {}

    for query in queries:
        results = agent.search_reddit(query=query, limit=3)
        summary = agent.summarize_results()

        # Collect all recommendations
        for rec in summary['popular_recommendations']:
            name = rec['recommendation']
            all_recommendations[name] = all_recommendations.get(name, 0) + rec['mentions']

    # Sort by total mentions
    print("\n📊 Product Mentions Across All Searches:")
    for product, count in sorted(all_recommendations.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {product}: {count} mentions")


# =============================================================================
# TIP 5: Save Results for Later Analysis
# =============================================================================

def save_and_analyze():
    """
    Save raw data for later processing or sharing
    """
    from reddit_agent import RedditResearchAgent
    import json
    from datetime import datetime

    agent = RedditResearchAgent()

    results = agent.search_reddit(query="best supplements", limit=5)
    summary = agent.summarize_results()

    # Save with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reddit_research_{timestamp}.json"

    with open(filename, 'w') as f:
        json.dump({
            "query": "best supplements",
            "timestamp": timestamp,
            "results": results,
            "summary": summary
        }, f, indent=2)

    print(f"✅ Saved to: {filename}")


# =============================================================================
# TIP 6: Filter Results by Sentiment
# =============================================================================

def find_controversial():
    """
    Find topics with mixed opinions (positive AND negative)
    """
    from reddit_agent import RedditResearchAgent

    agent = RedditResearchAgent()

    results = agent.search_reddit(query="protein powder pros and cons", limit=5)
    summary = agent.summarize_results()

    sentiment = summary['sentiment_analysis']

    # If roughly equal positive and negative, it's controversial
    if abs(sentiment['positive_mentions'] - sentiment['negative_mentions']) < 20:
        print("⚠️  This topic has mixed opinions - worth researching deeper!")
        print(f"   Positive: {sentiment['positive_mentions']}")
        print(f"   Negative: {sentiment['negative_mentions']}")


# =============================================================================
# TIP 7: Use Command Line for Quick Searches (No Coding!)
# =============================================================================

"""
Quick searches from terminal:

# Basic search
python reddit_agent.py "best protein powder"

# Search specific subreddits
python cli.py "whey protein" -s fitness,bodybuilding,nutrition

# Get more results (up to 50)
python cli.py "supplements" -l 20

# Save as JSON
python cli.py "best pre-workout" -o results.json

# All at once
python cli.py "creatine" -s fitness,bodybuilding -l 10 -o creatine_research.json

# Output only JSON (for processing)
python cli.py "supplements" -j > raw_data.json
"""

# =============================================================================
# TIP 8: Extract Specific Information from Recommendations
# =============================================================================

def analyze_recommendations():
    """
    Parse and analyze recommendation data
    """
    from reddit_agent import RedditResearchAgent
    import re

    agent = RedditResearchAgent()
    results = agent.search_reddit(query="best creatine", limit=5)
    summary = agent.summarize_results()

    # Group recommendations by category
    print("\n🏆 Recommendations Analysis:")
    print("=" * 50)

    for rec in summary['popular_recommendations']:
        name = rec['recommendation']
        mentions = rec['mentions']

        # Extract category if mentioned
        if "powder" in name.lower():
            category = "🥣 Powder"
        elif "capsule" in name.lower() or "pill" in name.lower():
            category = "💊 Capsules"
        else:
            category = "📦 Other"

        print(f"{category} {name}")
        print(f"   → Mentioned {mentions} times")


# =============================================================================
# TIP 9: Compare Subreddit Opinions
# =============================================================================

def compare_subreddits():
    """
    See if different communities have different opinions
    """
    from reddit_agent import RedditResearchAgent

    agent = RedditResearchAgent()

    subreddit_opinions = {}

    for subreddit in ["fitness", "bodybuilding", "nutrition", "supplements"]:
        results = agent.search_reddit(
            query="best protein",
            subreddits=[subreddit],
            limit=5
        )

        summary = agent.summarize_results()

        # Store top 3 recommendations for each subreddit
        subreddit_opinions[subreddit] = [
            rec['recommendation'] for rec in summary['popular_recommendations'][:3]
        ]

    print("\n🔍 Comparing Subreddit Opinions:")
    print("=" * 50)
    for sub, opinions in subreddit_opinions.items():
        print(f"\nr/{sub}:")
        for i, opinion in enumerate(opinions, 1):
            print(f"  {i}. {opinion}")


# =============================================================================
# TIP 10: Find Underrated Products
# =============================================================================

def find_hidden_gems():
    """
    Find products mentioned a few times (might be underrated)
    """
    from reddit_agent import RedditResearchAgent

    agent = RedditResearchAgent()
    results = agent.search_reddit(query="protein powder alternatives", limit=10)
    summary = agent.summarize_results()

    print("\n💎 Hidden Gem Products (mentioned 2-5 times):")
    print("=" * 50)

    for rec in summary['popular_recommendations']:
        mentions = rec['mentions']
        if 2 <= mentions <= 5:  # Not super popular, not rare
            print(f"  • {rec['recommendation']} ({mentions} mentions)")
            print("    → Might be underrated!")


# =============================================================================
# BONUS: Quick Reference
# =============================================================================

"""
KEY STATISTICS TO LOOK AT:

1. 🏆 Top Posts - Which discussions got most attention?
2. 💡 Top Themes - What keywords appear most?
3. 😊 Sentiment - Is overall opinion positive or negative?
4. ⭐ Popular Recommendations - What do people like most?

QUICK QUERIES:

For your use case (supplements):
• "best [supplement] for [goal]"
• "[supplement] brand comparison"
• "worth buying [product]?"
• "[product] review 2024"
• "[product] vs [competitor]"

BEST SUBREDDITS FOR RESEARCH:

Fitness: r/fitness, r/gym, r/bodybuilding
Nutrition: r/nutrition, r/EatCheapAndHealthy
Supplements: r/supplements, r/bodybuilding
Health: r/health, r/fitness, r/loseit

EXPORT YOUR FINDINGS:

# Save JSON results
python cli.py "query" -o results.json

# Then analyze with your favorite tool:
# - Excel/Sheets (import JSON)
# - Python/Pandas for advanced analysis
# - Tableau for visualization
"""


if __name__ == "__main__":
    print("🎓 Reddit Research Agent - Tips & Tricks")
    print("=" * 60)
    print("\nCheck the code in this file for examples of:")
    print("  1. Research supplements (your use case!)")
    print("  2. Compare multiple supplements")
    print("  3. Expert opinions only")
    print("  4. Track product mentions")
    print("  5. Save results for later")
    print("  6. Find controversial topics")
    print("  7. Command-line quick searches")
    print("  8. Analyze recommendations")
    print("  9. Compare subreddit opinions")
    print("  10. Find hidden gem products")
    print("\nUncomment a function and run this file to see it in action!")
