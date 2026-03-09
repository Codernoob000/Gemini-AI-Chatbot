#This is a simple chatbot using Google's Gemini model. It takes user input and generates a response based on that input. The chatbot will continue to interact with the user until they type 'exit'. 

import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3-flash-preview")

print("Jarvis: Hello! Ask me anything. Type 'exit' to stop.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Jarvis: Goodbye!")
        break

    response = model.generate_content(user_input)

    print("Jarvis:", response.text)