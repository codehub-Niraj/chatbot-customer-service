# Chatbot for Customer Service
# Author: Niraj Kumar

import random
from datetime import datetime

# Predefined responses
greetings = ["hi", "hello", "hey"]
greet_responses = ["Hello! कैसे मदद कर सकता हूँ?", "Hi! How can I assist you?", "Hey! What do you need?"]

farewell = ["bye", "exit", "quit"]
farewell_responses = ["Goodbye! Have a nice day 😊", "Bye! Visit again!", "Take care!"]

# Function to process user input
def chatbot():
    print("🤖 Chatbot: Welcome to Customer Service! (type 'bye' to exit)\n")

    while True:
        user = input("You: ").lower()

        # Greeting
        if any(word in user for word in greetings):
            print("Bot:", random.choice(greet_responses))

        # Price query
        elif "price" in user or "cost" in user:
            print("Bot: Our product prices start from ₹499. Visit our website for more details.")

        # Product info
        elif "product" in user:
            print("Bot: We offer electronics, clothing, and accessories.")

        # Timing
        elif "time" in user or "open" in user:
            print("Bot: We are open from 9 AM to 9 PM, Monday to Saturday.")

        # Contact
        elif "contact" in user or "phone" in user:
            print("Bot: You can contact us at +91-9876543210.")

        # Current time (NLP touch)
        elif "current time" in user:
            now = datetime.now().strftime("%H:%M:%S")
            print(f"Bot: Current time is {now}")

        # Farewell
        elif any(word in user for word in farewell):
            print("Bot:", random.choice(farewell_responses))
            break

        # Default response
        else:
            print("Bot: Sorry, I didn't understand. Can you please rephrase?")

# Run chatbot
if __name__ == "__main__":
    chatbot()