Rule-Based Chatbot in Python
Overview
This repository contains a simple rule-based chatbot built using Python. The chatbot uses if-elif-else conditions to simulate conversations, responding to greetings, questions, and commands. It is designed as a beginner-friendly project to practice control flow, modular coding, and project structuring.

Features
Interactive loop that keeps chatting until the user types "bye"

Rule-based responses using if-elif-else conditions

Text normalization for consistent input handling

Modular design with separate files for responses and utilities

Basic unit tests to validate chatbot behavior

Project Structure
Code
chatbot_project/
├── chatbot.py        # Main script with chatbot loop
├── responses.py      # Rule-based responses
├── utils.py          # Helper functions
├── tests/            # Unit tests
│   └── test_chatbot.py
├── README.md         # Documentation
├── requirements.txt  # Dependencies (empty for now)
└── .gitignore        # Ignore cache and temp files
Getting Started
Clone the repository:

bash
git clone https://github.com/your-username/chatbot_project.git
cd chatbot_project
Run the chatbot:

bash
python chatbot.py

Future Improvements
Add keyword matching for more flexible responses

Integrate APIs (e.g., weather, jokes)

Build a GUI or web interface using Tkinter or Flask
