import sys

from dotenv import load_dotenv

from .story_master import summarize_story


def main():
    load_dotenv()
    if len(sys.argv) != 2:
        sys.exit("Usage: python -m orchestrator <story file>")
    print(summarize_story(sys.argv[1]))


if __name__ == "__main__":
    main()
