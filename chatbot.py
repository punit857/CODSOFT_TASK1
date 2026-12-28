import re
import random
from datetime import datetime


def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    # Greetings
    if re.search(r"\b(hi|hello|hey|greetings|good morning|good afternoon|good evening)\b", text):
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there! What's on your mind?",
            "Hey! Ask me anything or type 'help' to see what I can do."
        ])

    # Bot identity
    elif re.search(r"\b(your name|who are you|what are you)\b", text):
        return "I am a rule-based chatbot built in Python for CodSoft AI Internship Task 1."

    # How are you
    elif re.search(r"\b(how are you|how's it going|how do you do)\b", text):
        return "I'm running smoothly and ready to chat! How are you doing?"

    # Current time
    elif re.search(r"\b(time|clock)\b", text):
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    # Current date
    elif re.search(r"\b(date|day|today)\b", text):
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {current_date}."

    # Help / capabilities
    elif re.search(r"\b(help|what can you do|commands|options)\b", text):
        return (
            "Here's what you can ask me:\n"
            "  - Say hello or ask how I am\n"
            "  - Ask my name or about this project\n"
            "  - Ask for the current time or date\n"
            "  - Ask for a joke\n"
            "  - Type 'bye' or 'exit' to end the chat"
        )

    # Jokes
    elif re.search(r"\b(joke|funny|laugh)\b", text):
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why was the computer cold? It left its Windows open.",
            "How many programmers does it take to change a light bulb? None—that's a hardware problem."
        ])

    # Project / CodSoft info
    elif re.search(r"\b(codsoft|internship|project|task)\b", text):
        return "This is Task 1 of the CodSoft Artificial Intelligence Internship: a rule-based chatbot using pattern matching."

    # Gratitude
    elif re.search(r"\b(thanks|thank you|thx|appreciate)\b", text):
        return "You're welcome! Let me know if you need anything else."

    # Default fallback
    else:
        return "I'm not sure I understand that yet. Type 'help' to see what I can answer."


def run_chatbot():
    print("=" * 50)
    print("   Rule-Based Chatbot (Type 'bye' to exit)")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Bot: Please type something so we can chat!")
            continue

        if re.search(r"\b(bye|exit|quit|goodbye)\b", user_input.lower()):
            print("Bot: Goodbye! Have a great day!")
            break

        response = get_response(user_input)
        print(f"Bot: {response}")


if __name__ == "__main__":
    run_chatbot()