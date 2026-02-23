import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from config import load_config
from crew import EditorialCrew


def main():
    load_config()

    print("==============================================")
    print("🤖 Welcome to the Smart Editorial Multi-Agent System 🤖")
    print("==============================================\n")

    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Enter the topic you want the agents to research and write about: ")

    if not topic.strip():
        print("Error: Topic cannot be empty.")
        sys.exit(1)

    try:
        crew = EditorialCrew(topic)
        result = crew.run()

        print("\n\n==============================================")
        print(" Workflow Complete! Final Output below:")
        print("==============================================\n")
        print(result)

    except Exception as e:
        print(f"\n An error occurred during execution: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
