# Basic Chatbot

def chatbot_response(user_input):
    """Returns a chatbot reply based on user input."""
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi! "
    elif "how are you" in user_input:
        return "I'm fine, thanks! How about you?"
    elif "bye" in user_input:
        return "Goodbye!  Have a great day!"
    elif "your name" in user_input:
        return "I'm ChatBot, your friendly Python assistant."
    else:
        return "Sorry, I don't understand that."

print(" ChatBot: Hello! Type 'bye' to exit.")

while True:
    user_message = input("You: ")
    reply = chatbot_response(user_message)
    print(" ChatBot:", reply)

    if "bye" in user_message.lower():
        break
