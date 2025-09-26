PyBot – Python Voice Assistant
Brief Summary---------

A Python-based personal voice assistant that automates tasks, responds to voice commands, and provides real-time information like weather and internet speed.

Overview--------

PyBot is a smart, voice-controlled assistant built using Python. It integrates speech recognition, text-to-speech, API services, and automation features to help users perform daily tasks hands-free. This 2025 edition includes new features like weather updates and internet speed tests.

Problem Statement

Modern users often need quick access to online information, productivity tools, and system operations without manually navigating multiple applications. PyBot addresses this by offering a voice-activated assistant that streamlines tasks efficiently.

Tools and Technologies

Programming Language: Python

Libraries/Modules: pyttsx3, SpeechRecognition, wikipedia, requests, speedtest-cli, smtplib, os

APIs: OpenWeatherMap API

Platform: Windows/Linux (Microphone access required)

Methods

Speech Recognition: Captures voice commands using the microphone.

Text-to-Speech: Provides spoken responses with pyttsx3.

Task Automation: Opens websites, applications, plays music, and sends emails.

API Integration:

Weather info: Fetches real-time data from OpenWeatherMap.

Internet speed: Uses speedtest-cli to measure download/upload speed.

OOP Principles: Functions and features are modular, allowing easy future expansion.

How to Run This Proect-----
Install dependencies-----

pip install pyttsx3 speechrecognition wikipedia requests speedtest-cli


Update placeholders in pybot.py:

Gmail credentials for email feature

OpenWeatherMap API key

Music folder path & application paths (VS Code, etc.)

Run the script:

python pybot.py


Speak commands like:

“Open YouTube”

“Play music”

“What’s the weather in Delhi?”

“Check internet speed”

“Exit”

Result and Conclusion------

PyBot successfully responds to voice commands, automates tasks, and provides real-time information, demonstrating speech recognition, API integration, and automation skills. It can improve productivity and serve as a foundation for more advanced AI assistants.

Future Work------

Add natural language processing for conversational AI.

Integrate calendar and reminders functionality.

Expand to cross-platform support (Mac/Linux) with GUI.

Add more APIs for news, stock prices, or smart home control.

