print("Welcome to the Python Chat Box!")
print("Type 'exit' to end the chat.\n")

while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("ChatBot: Goodbye!")
            break

        # Very simple response logic
        if "hello" in user_input.lower():
            print("ChatBot: Hi there!")
        elif "how are you" in user_input.lower():
            print("ChatBot: I'm just code, but I'm doing great!")
        elif "name" in user_input.lower():
            print("ChatBot: I'm a simple Python chatbot.")
        else:
            print("ChatBot: I heard you say:", user_input)
    

