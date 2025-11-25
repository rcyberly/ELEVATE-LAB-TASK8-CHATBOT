def get_response(user_input: str) -> str:
    if user_input in ["hi", "hello", "hey"]:
        return "Hello there! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing great! Thanks for asking."

    elif "name" in user_input:
        return "My name is RuleBot, your simple chatbot assistant."

    elif "weather" in user_input:
        return "I can't check the weather yet, but it's always sunny in my world!"

    elif "help" in user_input:
        return "Sure! I can chat with you, answer simple questions, or just keep you company."

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    

    else:
        return "Sorry, I don't understand that. Try asking something else."
