# CodeAlpha Python Internship - Task 4: Basic Chatbot

## Project Description
This is a simple, beginner-friendly command-line chatbot built with Python. It is created as Task 4 for the CodeAlpha Python Internship. The chatbot can hold a basic conversation, respond to common greetings, answer simple predefined questions, and handle unrecognized inputs gracefully.

## Features
- **Interactive Chat Loop:** Continuously takes input from the user until an exit command is given.
- **Basic Greetings:** Responds to greetings like "hello", "hi", and "hey".
- **Question Handling:** Answers basic questions like "what is your name" and "how are you".
- **Keyword Recognition:** Detects keywords like "python" and provides a related response.
- **Case Insensitive:** Understands user input regardless of uppercase or lowercase letters.
- **Graceful Fallback:** Politely informs the user if it doesn't understand the input.

## Technologies Used
- Python 3 (Standard Library)

## How to Run
1. Make sure you have Python installed on your system.
2. Open your terminal or command prompt.
3. Navigate to the directory containing this project.
4. Run the following command:
   ```bash
   python chatbot.py
   ```

## Example Conversation
```
========================================
          Welcome to Chatbot!           
========================================
Type 'bye', 'exit', or 'quit' to end the chat.
----------------------------------------
You: Hello
Chatbot: Hello there! How can I help you today?
You: how are you?
Chatbot: I'm just a computer program, but I'm doing great! How about you?
You: what is your name
Chatbot: I am a simple Chatbot created for the CodeAlpha Python Internship.
You: tell me about Python
Chatbot: Python is a fantastic, versatile programming language. It's great for beginners and professionals alike!
You: What is the weather like?
Chatbot: I'm sorry, I don't understand that. Could you try asking something else?
You: quit
Chatbot: Goodbye! Have a great day!
```
