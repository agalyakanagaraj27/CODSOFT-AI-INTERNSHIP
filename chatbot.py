print("Welcome to CodSoft Chatbot!")

while True:
    user = input("You: ").lower()

    if user == "hi":
        print("Bot: Hello!")
    elif user == "hello":
        print("Bot: Hi!")
    elif user == "how are you":
        print("Bot: I am fine. How about you?")
    elif user == "what is your name":
        print("Bot: My name is CodSoft Bot.")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")