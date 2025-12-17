
import json
import random
import datetime
import nltk
from nltk.tokenize import word_tokenize



# Download NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')

# Load intents with UTF-8 (IMPORTANT)
with open("intents.json", encoding="utf-8") as file:
    data = json.load(file)

# Time-based greeting
def time_greeting():
    hour = datetime.datetime.now().hour

    if 5 <= hour < 12:
        return "Good Morning 😊"
    elif 12 <= hour < 17:
        return "Good Afternoon 🌤️"
    elif 17 <= hour < 21:
        return "Good Evening 🌆"
    else:
        return "Good Night 🌙"

# Chatbot logic
def chatbot(user_input):
    user_input = user_input.lower()
    user_words = word_tokenize(user_input)

    # Emoji detection
    emojis = ["😊", "😄", "😁", "😂", "❤️", "😍"]
    if any(emoji in user_input for emoji in emojis):
        return random.choice([
            "I see you're happy! 😄",
            "That smile made my day 😊",
            "Feeling good, huh? 😍"
        ])

    # Greeting detection
    if any(word in user_words for word in ["hi", "hello", "hey"]):
        return time_greeting() + "! How can I help you?"

    # Intent matching
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_words = word_tokenize(pattern.lower())

            if any(word in user_words for word in pattern_words):
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand that."

# Main loop
print("Bot: Hello! Type 'quit' to exit.")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Bot: Goodbye! 👋")
        break

    print("Bot:", chatbot(user_input))



        
        
    



