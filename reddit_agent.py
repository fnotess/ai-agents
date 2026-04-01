#!/usr/bin/env python3
"""
Reddit Research Agent
Searches Reddit for discussions on a given topic and provides a comprehensive summary.
"""

import os
import json
from typing import List, Dict
from dotenv import load_dotenv
import praw
from collections import Counter
import re

# Load environment variables
load_dotenv()

class RedditResearchAgent:
    def __init__(self):
        """Initialize the Reddit agent with API credentials."""
        self.reddit = self._init_reddit()
        self.discussions = []
        self.summaries = []

    def _init_reddit(self):
        """Initialize Reddit API connection using environment variables."""
        client_id = os.getenv("REDDIT_CLIENT_ID")
        client_secret = os.getenv("REDDIT_CLIENT_SECRET")
        user_agent = os.getenv("REDDIT_USER_AGENT", "RedditResearchAgent/1.0")

        if not client_id or not client_secret:
            raise ValueError(
                "REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET environment variables are required.\n"
                "See: https://www.reddit.com/prefs/apps"
            )

        return praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )

    def search_reddit(self, query: str, subreddits: List[str] = None, limit: int = 5) -> Dict:
        """
        Search Reddit for discussions on a given topic.

        Args:
            query: The search query
            subreddits: Specific subreddits to search (if None, searches r/all)
            limit: Maximum number of posts per subreddit

        Returns:
            Dictionary containing search results
        """
        print(f"\n🔍 Searching Reddit for: '{query}'")
        print(f"   Limit: {limit} posts per source")

        results = {
            "query": query,
            "posts": []
        }

        # Default subreddits if none provided
        if subreddits is None:
            subreddits = ["all"]

        for subreddit_name in subreddits:
            try:
                print(f"   📍 Searching r/{subreddit_name}...", end=" ")
                subreddit = self.reddit.subreddit(subreddit_name)
                posts = subreddit.search(query, time_filter="month", sort="relevance", limit=limit)

                post_count = 0
                for post in posts:
                    post_data = {
                        "subreddit": subreddit_name,
                        "title": post.title,
                        "url": post.url,
                        "score": post.score,
                        "comments": self._extract_comments(post),
                        "author": str(post.author),
                        "created_utc": post.created_utc,
                    }
                    results["posts"].append(post_data)
                    post_count += 1

                print(f"✓ Found {post_count} posts")
            except Exception as e:
                print(f"✗ Error: {str(e)}")

        print(f"\n✅ Total posts collected: {len(results['posts'])}")
        self.discussions = results["posts"]
        return results

    def _extract_comments(self, post, max_comments: int = 20) -> List[Dict]:
        """
        Extract top comments from a post.

        Args:
            post: Reddit post object
            max_comments: Maximum number of comments to extract

        Returns:
            List of comment data
        """
        comments = []
        try:
            post.comments.replace_more(limit=0)  # Remove "more comments" placeholder

            for i, comment in enumerate(post.comments.list()):
                if i >= max_comments:
                    break

                # Skip deleted or removed comments
                if comment.body in ["[deleted]", "[removed]"]:
                    continue

                comments.append({
                    "author": str(comment.author),
                    "score": comment.score,
                    "text": comment.body[:500],  # Limit to 500 chars
                })
        except Exception as e:
            pass  # Silently fail if comments can't be extracted

        return comments

    def summarize_results(self, use_ai: bool = False) -> Dict:
        """
        Summarize the collected Reddit discussions.

        Args:
            use_ai: Whether to use AI for summarization (requires API key)

        Returns:
            Comprehensive summary
        """
        if not self.discussions:
            return {"error": "No discussions to summarize"}

        print(f"\n📊 Analyzing {len(self.discussions)} posts...")

        summary = {
            "total_posts": len(self.discussions),
            "top_posts": self._rank_posts(),
            "common_themes": self._extract_themes(),
            "sentiment_analysis": self._analyze_sentiment(),
            "popular_recommendations": self._extract_recommendations(),
        }

        # Optional: Use AI to create a narrative summary
        if use_ai:
            summary["ai_summary"] = self._generate_ai_summary()

        return summary

    def _rank_posts(self, top_n: int = 5) -> List[Dict]:
        """Get the top-ranked posts by score."""
        sorted_posts = sorted(
            self.discussions,
            key=lambda x: x["score"],
            reverse=True
        )[:top_n]

        return [
            {
                "title": p["title"],
                "subreddit": p["subreddit"],
                "score": p["score"],
                "url": p["url"],
                "comment_count": len(p["comments"])
            }
            for p in sorted_posts
        ]

    def _extract_themes(self) -> List[Dict]:
        """Extract common themes from discussions."""
        all_text = " ".join([
            p["title"] + " " + " ".join([c["text"] for c in p["comments"]])
            for p in self.discussions
        ]).lower()

        # Simple keyword extraction
        words = re.findall(r'\b[a-z]{4,}\b', all_text)
        common_words = Counter(words).most_common(10)

        # Filter out common stopwords
        stopwords = {
            "that", "this", "with", "from", "have", "they", "been",
            "are", "for", "you", "what", "your", "their", "about"
        }

        themes = [
            {"keyword": word, "frequency": count}
            for word, count in common_words
            if word not in stopwords
        ]

        return themes

    def _analyze_sentiment(self) -> Dict:
        """Analyze overall sentiment of discussions."""
        positive_keywords = ["best", "great", "love", "excellent", "recommend", "works", "amazing"]
        negative_keywords = ["bad", "worst", "hate", "terrible", "waste", "avoid", "disappointed"]

        positive_count = 0
        negative_count = 0

        for post in self.discussions:
            text = (post["title"] + " " + " ".join([c["text"] for c in post["comments"]])).lower()

            for keyword in positive_keywords:
                if keyword in text:
                    positive_count += 1

            for keyword in negative_keywords:
                if keyword in text:
                    negative_count += 1

        return {
            "positive_mentions": positive_count,
            "negative_mentions": negative_count,
            "overall_sentiment": "positive" if positive_count > negative_count else "negative" if negative_count > positive_count else "neutral"
        }

    def _extract_recommendations(self) -> List[Dict]:
        """Extract popular recommendations mentioned in discussions."""
        recommendations = {}

        recommendation_keywords = [
            r"recommend[\s\w]*([\w\s]+?)(?:\.|,|;|\n)",
            r"best[\s]+([\w\s]+?)(?:\.|,|;|\n)",
            r"try[\s]+([\w\s]+?)(?:\.|,|;|\n)",
            r"use[\s]+([\w\s]+?)(?:\.|,|;|\n)"
        ]

        for post in self.discussions:
            text = post["title"] + " " + " ".join([c["text"] for c in post["comments"]])

            for pattern in recommendation_keywords:
                matches = re.findall(pattern, text, re.IGNORECASE)
                for match in matches:
                    match = match.strip()
                    if len(match) > 2 and len(match) < 100:
                        recommendations[match] = recommendations.get(match, 0) + 1

        # Sort by frequency
        sorted_recs = sorted(
            recommendations.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]

        return [
            {"recommendation": rec, "mentions": count}
            for rec, count in sorted_recs
        ]

    def _generate_ai_summary(self) -> str:
        """Generate an AI-powered summary using available APIs."""
        try:
            # Try using Anthropic Claude
            from anthropic import Anthropic

            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                return "AI summary requires ANTHROPIC_API_KEY environment variable"

            client = Anthropic()

            # Prepare text for summarization
            text = self._prepare_text_for_ai()

            message = client.messages.create(
                model="claude-3-sonnet-20240229",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": f"Summarize these Reddit discussions about the topic and highlight the most popular recommendations:\n\n{text}"
                    }
                ]
            )

            return message.content[0].text

        except ImportError:
            return "Install 'anthropic' package for AI summaries: pip install anthropic"
        except Exception as e:
            return f"AI summary generation failed: {str(e)}"

    def _prepare_text_for_ai(self) -> str:
        """Prepare collected data for AI summarization."""
        text_parts = []

        for post in self.discussions[:10]:  # Limit to top 10 posts
            text_parts.append(f"**Post: {post['title']}** (r/{post['subreddit']})")
            text_parts.append(f"Score: {post['score']}")

            for comment in post["comments"][:3]:  # Top 3 comments per post
                text_parts.append(f"- {comment['text']}")

            text_parts.append("")

        return "\n".join(text_parts)

    def print_report(self, summary: Dict):
        """Print a formatted report of findings."""
        print("\n" + "="*70)
        print("📋 REDDIT RESEARCH SUMMARY")
        print("="*70)

        print(f"\n📊 Overview:")
        print(f"   Total Posts Analyzed: {summary['total_posts']}")

        print(f"\n🏆 Top Posts:")
        for i, post in enumerate(summary['top_posts'], 1):
            print(f"   {i}. {post['title'][:50]}...")
            print(f"      r/{post['subreddit']} | Score: {post['score']} | Comments: {post['comment_count']}")
            print(f"      URL: {post['url']}")

        print(f"\n💡 Top Themes:")
        for theme in summary['common_themes'][:5]:
            print(f"   - {theme['keyword']}: {theme['frequency']} mentions")

        print(f"\n😊 Sentiment Analysis:")
        sentiment = summary['sentiment_analysis']
        print(f"   Positive: {sentiment['positive_mentions']} | Negative: {sentiment['negative_mentions']}")
        print(f"   Overall: {sentiment['overall_sentiment'].upper()}")

        print(f"\n⭐ Popular Recommendations:")
        for i, rec in enumerate(summary['popular_recommendations'][:10], 1):
            print(f"   {i}. {rec['recommendation']} ({rec['mentions']} mentions)")

        if "ai_summary" in summary:
            print(f"\n🤖 AI Summary:")
            print(summary['ai_summary'])

        print("\n" + "="*70)


def main():
    """Main entry point for the Reddit Research Agent."""
    import sys

    # Get query from command line or prompt user
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = input("\n🔎 Enter your Reddit search query: ").strip()

    if not query:
        print("❌ Query cannot be empty")
        return

    try:
        # Initialize agent
        agent = RedditResearchAgent()

        # Search Reddit
        results = agent.search_reddit(
            query=query,
            subreddits=None,  # Searches r/all
            limit=5  # 5 posts per subreddit
        )

        # Summarize results
        summary = agent.summarize_results(use_ai=False)  # Set to True if you have API key

        # Print report
        agent.print_report(summary)

        # Save results to JSON
        output_file = f"reddit_search_{query.replace(' ', '_')}.json"
        with open(output_file, 'w') as f:
            json.dump({
                "query": query,
                "results": results,
                "summary": summary
            }, f, indent=2)

        print(f"\n💾 Results saved to: {output_file}")

    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        print("\nTo set up Reddit API:")
        print("1. Go to https://www.reddit.com/prefs/apps")
        print("2. Create a 'script' application")
        print("3. Create a .env file with:")
        print("   REDDIT_CLIENT_ID=your_client_id")
        print("   REDDIT_CLIENT_SECRET=your_client_secret")
        print("   REDDIT_USER_AGENT=RedditResearchAgent/1.0")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
