
from logging import config


user_input = input("Enter your name: ")
print("Bot: Hello i am a simple chatbot.Type 'Quit' to exit, " + user_input + "!")
while True:
    user_input = input("You: ").lower()
    if"Quit" in user_input or"Exit" in user_input:
        print("Bot: Goodbye, " + user_input + "!")
        break
    elif "hello" in user_input or"hi" in user_input or "hey"in user_input:
        print("Bot:hi there i am rhahim, a simple rule-based chatbot.")
    elif "help" in user_input:
        print("Bot: you can ask me about my name or say hello")
    else:
        print("Bot: sorry i don't understand that.")
        