def chatbot():
    print("Welcome to my Chatbot!")
    print("You can talk to me.")
    print("\nAvailable commands:")
    print("1. hello")
    print("2. how are you")
    print("3. what is your name")
    print("4. what can you do")
    print("5. bye")
    print("Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: I'm a Python Chatbot.")

        elif user == "what can you do":
            print("Bot: I can chat with you and answer simple questions.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
