
def chatbot(user_input):

    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":
        return "I am a simple Python chatbot."

    elif user_input == "what can you do":
        return "I can answer simple questions."

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that."

print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")

while True:

    user = input("\nYou: ")

    response = chatbot(user)

    print("Bot:", response)

    if user.lower() == "bye":
        break
