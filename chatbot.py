from responses import get_response
from utils import normalize_text

def chatbot():
    print("Hello! I am your chatbot 🤖. Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        text = normalize_text(user_input)

        response = get_response(text)
        print("Chatbot:", response)

        if text in ["bye", "exit", "quit"]:
            break

if __name__ == "__main__":
    chatbot()
