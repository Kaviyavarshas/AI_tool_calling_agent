"""
===========================================================
Agentic AI - Multi Tool Assistant
Author : Ria
Description:
Main entry point of the application.
===========================================================
"""

from agent import run_agent


def main():
    print("=" * 60)
    print("Agentic AI - Multi Tool Assistant")
    print("=" * 60)
    print("\nAvailable Tools")
    print("-" * 60)
    print("1. Calculator")
    print("2. Date & Time")
    print("3. Wikipedia")
    print("4. General AI Questions")
    print("\nType 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                print("\n Thank you for using AI Tool Calling Agent!")
                break

            if not user_input:
                continue

            response = run_agent(user_input)

            print("\nAssistant:")
            print("-" * 60)
            print(response)
            print("-" * 60)

        except KeyboardInterrupt:
            print("\n\nSession terminated.")
            break

        except Exception as e:
            print(f"\n Error: {e}")


if __name__ == "__main__":
    main()