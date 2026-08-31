def get_response(user_input):
    """
    Generate a response based on the user's input.
    The input is matched case-insensitively.
    """
    # Convert the user input to lowercase to make matching case-insensitive
    user_input = user_input.lower().strip()

    # Predefined rules for responding to common inputs
    if user_input in ['hello', 'hi', 'hey']:
        return "Hello there! How can I help you today?"
    
    elif user_input in ['how are you', 'how are you?']:
        return "I'm just a computer program, but I'm doing great! How about you?"
    
    elif user_input in ['what is your name', 'what is your name?']:
        return "I am a simple Chatbot created for the CodeAlpha Python Internship."
    
    elif user_input in ['what can you do', 'what can you do?']:
        return "I can chat with you, answer basic questions, and keep you company!"
    
    elif 'python' in user_input:
        return "Python is a fantastic, versatile programming language. It's great for beginners and professionals alike!"
    
    # Fallback response for unknown inputs
    else:
        return "I'm sorry, I don't understand that. Could you try asking something else?"

def start_chat():
    """
    Main function to run the chatbot loop.
    """
    print("========================================")
    print("          Welcome to Chatbot!           ")
    print("========================================")
    print("Type 'bye', 'exit', or 'quit' to end the chat.")
    print("----------------------------------------")
    
    while True:
        # Get input from the user
        try:
            user_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print("\nChatbot: Goodbye! Have a great day!")
            break
            
        # Check if the user wants to exit
        if user_input.lower().strip() in ['bye', 'exit', 'quit']:
            print("Chatbot: Goodbye! Have a great day!")
            break
            
        # If input is empty, just continue
        if not user_input.strip():
            continue
            
        # Get and print the chatbot's response
        response = get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    start_chat()
