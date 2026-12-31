"""Command-line entry point for the Smart Study & Productivity Agent."""
import argparse
from agent import build_agent

def main():
    parser = argparse.ArgumentParser(description="Single AI agent with practical tools")
    parser.add_argument("--once", help="Send one prompt and exit")
    parser.add_argument("--new-session", action="store_true", help="Start a fresh session")
    parser.add_argument("--session", default="default", help="Session ID to continue")
    args = parser.parse_args()

    session_id = args.session
    if args.new_session:
        session_id = "session-" + __import__("datetime").datetime.now().strftime("%Y%m%d-%H%M%S")

    agent = build_agent()
    if args.once:
        agent.print_response(args.once, session_id=session_id, stream=False)
        return

    print("\nSmart Study & Productivity Assistant")
    print("Ask me to calculate, search the web, check date/time, or manage notes.")
    print("Type 'exit' to quit.\n")
    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not prompt:
            continue
        try:
            agent.print_response(prompt, session_id=session_id, stream=False)
        except Exception as exc:
            print(f"Agent error: {exc}")

if __name__ == "__main__":
    main()
