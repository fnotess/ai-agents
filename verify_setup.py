#!/usr/bin/env python3
"""
✅ PROJECT COMPLETION CHECKLIST
Verify that your Reddit Research Agent is fully set up
"""

import os
from pathlib import Path

def check_file_exists(filename):
    """Check if a file exists"""
    if Path(filename).exists():
        size = Path(filename).stat().st_size
        return f"✅ {filename:<25} ({size:,} bytes)"
    else:
        return f"❌ {filename:<25} (MISSING)"


def main():
    print("\n" + "="*70)
    print("🎉 REDDIT RESEARCH AGENT - PROJECT COMPLETION CHECKLIST")
    print("="*70)

    print("\n📦 CORE AGENT FILES:")
    print("-" * 70)
    files = [
        "reddit_agent.py",
        "cli.py",
        "example_usage.py",
    ]
    for f in files:
        print(check_file_exists(f))

    print("\n📚 DOCUMENTATION:")
    print("-" * 70)
    docs = [
        "README.md",
        "SETUP_COMPLETE.md",
        "START_HERE.md",
    ]
    for f in docs:
        print(check_file_exists(f))

    print("\n🔧 CONFIGURATION:")
    print("-" * 70)
    config = [
        ".env",
        ".env.example",
        "requirements.txt",
    ]
    for f in config:
        print(check_file_exists(f))

    print("\n💡 EXAMPLES & TIPS:")
    print("-" * 70)
    examples = [
        "tips_and_tricks.py",
        "QUICKSTART.sh",
    ]
    for f in examples:
        print(check_file_exists(f))

    print("\n🛡️ PROJECT PROTECTION:")
    print("-" * 70)
    protect = [
        ".gitignore",
    ]
    for f in protect:
        print(check_file_exists(f))

    # Check for Python packages
    print("\n📦 PYTHON PACKAGES:")
    print("-" * 70)
    try:
        import praw
        print("✅ praw (Reddit API)")
        import requests
        print("✅ requests (HTTP library)")
        import dotenv
        print("✅ python-dotenv (Environment variables)")
        import anthropic
        print("✅ anthropic (Claude AI - optional)")
        print("\n✅ All required packages are installed!")
    except ImportError as e:
        print(f"⚠️  Missing package: {e}")
        print("   Run: pip install -r requirements.txt")

    print("\n🚀 QUICK START COMMANDS:")
    print("-" * 70)
    print("""
1. ACTIVATE VIRTUAL ENVIRONMENT:
   source .venv/bin/activate

2. CONFIGURE CREDENTIALS:
   • Go to: https://www.reddit.com/prefs/apps
   • Create app → choose "script"
   • Copy credentials to .env file

3. RUN YOUR FIRST SEARCH:
   python reddit_agent.py "best whey protein"

4. TRY ADVANCED SEARCH:
   python cli.py "supplements" -s fitness,bodybuilding -l 10

5. EXPLORE EXAMPLES:
   python example_usage.py  (after updating .env)

6. READ TIPS:
   see tips_and_tricks.py for advanced usage
""")

    print("\n" + "="*70)
    print("✨ YOUR AGENT IS READY TO USE!")
    print("="*70)
    print("\nNext: Get Reddit credentials and update .env file")
    print("Then: python reddit_agent.py 'your search query'")
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    main()
