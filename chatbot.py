
# ============================================
# BASIC CHATBOT
# CodeAlpha Python Programming Internship
# Task 3
# ============================================

import datetime

# Function to display the welcome message
def welcome_message():
    print("\n" + "=" * 50)
    print("              WELCOME TO CHATBOT")
    print("=" * 50)
    print("Chatbot: Hello! I am your Python Chatbot.")
    print("Chatbot: I am here to have a simple conversation.")
    print("Chatbot: Type 'help' to see what I can do.")
    print("Chatbot: Type 'bye' to end the conversation.")
    print("=" * 50)


# Function to display available commands
def show_help():
    print("\n========== AVAILABLE COMMANDS ==========")
    print("1. hello              - Greet the chatbot")
    print("2. how are you        - Ask how the chatbot is")
    print("3. what is your name  - Know the chatbot's name")
    print("4. who created you    - Know about the creator")
    print("5. what can you do    - Know chatbot features")
    print("6. time               - Check current time")
    print("7. date               - Check today's date")
    print("8. thank you          - Say thanks")
    print("9. help               - Show available commands")
    print("10. bye               - Exit the chatbot")
    print("=" * 40)


# Function to generate chatbot responses
def get_response(user_input):

    # Convert input to lowercase
    user_input = user_input.lower().strip()

    # Greeting responses
    if user_input in ["hello", "hi", "hey", "good morning",
                      "good afternoon", "good evening"]:
        return "Hello! Nice to meet you. How can I help you?"

    # Asking about chatbot
    elif user_input in ["how are you", "how are you doing"]:
        return "I'm doing great! Thanks for asking. How about you?"

    elif user_input in ["what is your name", "your name"]:
        return "My name is PyBot. I am a simple Python chatbot."

    elif user_input in ["who created you", "who made you"]:
        return "I was created using Python programming."

    # Chatbot capabilities
    elif user_input in ["what can you do", "your features"]:
        return "I can greet you, answer simple questions, tell the date and time, and have a basic conversation."

    # Date and time
    elif user_input == "time":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return "The current time is " + current_time

    elif user_input == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return "Today's date is " + current_date

    # General conversation
    elif user_input in ["thank you", "thanks"]:
        return "You're welcome! Happy to help you."

    elif user_input in ["i am fine", "i am good", "fine"]:
        return "That's great! I'm glad to hear that."

    elif user_input in ["what is python", "tell me about python"]:
        return "Python is a popular programming language used in web development, automation, data science, and artificial intelligence."

    elif user_input in ["good", "great", "awesome"]:
        return "That's wonderful! Keep smiling."

    elif user_input in ["sorry", "i am sorry"]:
        return "No problem! Don't worry."

    # Help command
    elif user_input == "help":
        show_help()
        return "These are the commands I understand. What would you like to ask?"

    # Exit command
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! It was nice chatting with you. Have a great day!"

    # Default response
    else:
        return "Sorry, I don't understand that. Please try another message or type 'help'."


# Main function to run the chatbot
def start_chatbot():

    welcome_message()

    while True:

        # Get input from the user
        user_message = input("\nYou: ").strip()

        # Check for empty input
        if user_message == "":
            print("Chatbot: Please enter something.")
            continue

        # Get chatbot response
        response = get_response(user_message)

        # Display response
        print("\nChatbot:", response)

        # Stop chatbot when user exits
        if user_message.lower().strip() in [
            "bye", "goodbye", "exit", "quit"
        ]:
            print("\n" + "=" * 50)
            print("          CHAT SESSION ENDED")
            print("=" * 50)
            break


# Run the chatbot
if __name__ == "__main__":
    start_chatbot()
