# ----------------------------------------------------------
# TASK 4: Basic Chatbot
# ----------------------------------------------------------
# Description:
# A simple rule-based chatbot that replies to basic greetings
# and questions using predefined responses.
#
# Key Concepts:
#   - if-elif conditions
#   - loops
#   - functions
#   - input and output
# ----------------------------------------------------------

def chatbot_response(user_input):
    """Returns chatbot replies based on user messages"""
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return "Hi there! 👋"
    elif user_input in ["how are you", "how are you doing", "good there?"]:
        return "I'm doing great, thanks for asking! 😊"
    elif user_input in ["what is your name", "who are you", "about you"]:
        return "I'm your friendly Python chatbot 🤖"
    elif user_input in ["bye", "goodbye", "exit"]:
        return "Goodbye! Have a nice day! 👋"
    else:
        return "I'm not sure I understand that. Could you rephrase?"

# --- Main Chat Loop ---
print("🤖 Chatbot: Hello! Type 'bye' anytime to exit.\n")

while True:
    user_message = input("You: ")
    reply = chatbot_response(user_message)
    print(f"Chatbot: {reply}")

    if user_message.lower() in ["bye", "goodbye", "exit"]:
        break
