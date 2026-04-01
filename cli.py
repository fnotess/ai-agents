#!/usr/bin/env python3
"""
CLI tool for the Reddit Research Agent
Provides an interactive interface with additional options
"""

import argparse
import json
from reddit_agent import RedditResearchAgent


def main():
    parser = argparse.ArgumentParser(
        description="Search Reddit for discussions and get AI-powered summaries"
    )

    parser.add_argument(
        "query",
        nargs="*",
        help="Your search query (e.g., 'best whey protein flavors')"
    )

    parser.add_argument(
        "-s", "--subreddits",
        type=str,
        default=None,
        help="Comma-separated list of subreddits to search (e.g., 'fitness,nutrition,bodybuilding')"
    )

    parser.add_argument(
        "-l", "--limit",
        type=int,
        default=5,
        help="Number of posts to fetch per subreddit (default: 5)"
    )

    parser.add_argument(
        "-ai", "--use-ai",
        action="store_true",
        help="Enable AI-powered summary (requires ANTHROPIC_API_KEY)"
    )

    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="Output results as JSON instead of formatted report"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Save results to a specific file"
    )

    args = parser.parse_args()

    # Get query
    if args.query:
        query = " ".join(args.query)
    else:
        query = input("🔎 Enter your Reddit search query: ").strip()

    if not query:
        print("❌ Query cannot be empty")
        return

    # Parse subreddits
    subreddits = None
    if args.subreddits:
        subreddits = [s.strip() for s in args.subreddits.split(",")]

    try:
        # Initialize and run
        agent = RedditResearchAgent()

        print(f"\n🚀 Starting search for: '{query}'")
        print(f"   Subreddits: {subreddits if subreddits else 'r/all'}")
        print(f"   Limit: {args.limit} posts per source")
        print(f"   AI Summary: {'Enabled' if args.use_ai else 'Disabled'}")

        # Search
        results = agent.search_reddit(
            query=query,
            subreddits=subreddits,
            limit=args.limit
        )

        if not results["posts"]:
            print("❌ No posts found for this query. Try a different search term.")
            return

        # Summarize
        summary = agent.summarize_results(use_ai=args.use_ai)

        # Output
        if args.json:
            output = {
                "query": query,
                "results": results,
                "summary": summary
            }
            print(json.dumps(output, indent=2))
        else:
            agent.print_report(summary)

        # Save to file if requested
        if args.output:
            with open(args.output, 'w') as f:
                json.dump({
                    "query": query,
                    "results": results,
                    "summary": summary
                }, f, indent=2)
            print(f"\n💾 Results saved to: {args.output}")

    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
