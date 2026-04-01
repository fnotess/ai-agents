#!/usr/bin/env python3
"""
Example usage of the Reddit Research Agent
"""

from reddit_agent import RedditResearchAgent

# Example 1: Simple search with basic summarization
def example_basic_search():
    """Basic example: search and get summary"""
    agent = RedditResearchAgent()

    # Search for a topic
    results = agent.search_reddit(
        query="best whey protein flavors",
        limit=5
    )

    # Summarize the results
    summary = agent.summarize_results(use_ai=False)

    # Print the report
    agent.print_report(summary)


# Example 2: Search specific subreddits
def example_specific_subreddits():
    """Search within specific subreddits"""
    agent = RedditResearchAgent()

    results = agent.search_reddit(
        query="best creatine supplement",
        subreddits=["fitness", "bodybuilding", "nutrition", "gym"],
        limit=5
    )

    summary = agent.summarize_results(use_ai=False)
    agent.print_report(summary)


# Example 3: Using AI for enhanced summaries (requires API key)
def example_with_ai_summary():
    """Use AI for more intelligent summarization"""
    agent = RedditResearchAgent()

    results = agent.search_reddit(
        query="best pre-workout supplement",
        subreddits=["fitness", "bodybuilding"],
        limit=5
    )

    # Set use_ai=True to generate AI-powered narrative
    summary = agent.summarize_results(use_ai=True)
    agent.print_report(summary)


# Example 4: Batch processing multiple queries
def example_batch_queries():
    """Search multiple topics and compare"""
    queries = [
        "best whey protein",
        "best BCAA supplement",
        "best creatine",
    ]

    agent = RedditResearchAgent()

    for query in queries:
        print(f"\n\n{'='*70}")
        print(f"Searching: {query}")
        print(f"{'='*70}")

        results = agent.search_reddit(query=query, limit=3)
        summary = agent.summarize_results(use_ai=False)
        agent.print_report(summary)


if __name__ == "__main__":
    # Uncomment the example you want to run:

    # example_basic_search()
    example_specific_subreddits()
    # example_with_ai_summary()
    # example_batch_queries()
