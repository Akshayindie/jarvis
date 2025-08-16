import pyttsx3
import webbrowser
from datetime import datetime
import requests
import re
import os
import random

# Constants for AI
API_KEY = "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"
MODEL = "mistralai/mistral-small-3.2-24b-instruct:free"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Text-to-Speech function
def speak(audio):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # You can try voices[0] if needed
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    engine.say(audio)
    engine.runAndWait()

# Greeting based on time
def greeting():
    h = int(datetime.now().strftime("%H"))
    if 0 <= h < 12:
        speak("Good Morning ")
    elif 12 <= h < 17:
        speak("Good Afternoon")
    else:
        speak("Good Evening")

# Clean AI text output
def clean_text(text):
    return re.sub(r'[^\w\s,.?!]', '', text)

# Call AI model
def get_ai_response(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    }
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        reply = response.json()["choices"][0]["message"]["content"]
        return reply.strip()
    except requests.exceptions.HTTPError as http_err:
        print(f"[HTTP ERROR] {response.status_code}: {response.text}")
        return "There was an HTTP error while contacting the AI service."
    except Exception as e:
        print(f"[ERROR] {e}")
        return "Sorry, an error occurred while connecting to the AI service."

# ---------- Mini Games ----------
def play_random_game():
    games = [guess_the_number, rock_paper_scissors, math_quiz]
    game = random.choice(games)
    game()

def guess_the_number():
    speak("Let's play Guess the Number. I have picked a number between 1 and 10.")
    number = random.randint(1, 10)
    for i in range(3):
        guess = input("Guess the number (1-10): ")
        if not guess.isdigit():
            speak("Please enter a valid number.")
            continue
        guess = int(guess)
        if guess == number:
            speak("You guessed it right! Well done!")
            return
        elif guess < number:
            speak("Too low!")
        else:
            speak("Too high!")
    speak(f"Sorry, the number was {number}")

def rock_paper_scissors():
    speak("Let's play Rock Paper Scissors. Type your choice.")
    options = ["rock", "paper", "scissors"]
    user = input("Your choice (rock/paper/scissors): ").lower()
    if user not in options:
        speak("Invalid choice. Try again next time.")
        return
    computer = random.choice(options)
    speak(f"I chose {computer}")
    if user == computer:
        speak("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        speak("You win!")
    else:
        speak("I win!")

def math_quiz():
    speak("Let's play a quick math quiz.")
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    answer = num1 + num2
    guess = input(f"What is {num1} + {num2}? ")
    if guess.strip().isdigit() and int(guess) == answer:
        speak("Correct!")
    else:
        speak(f"Wrong. The correct answer was {answer}")

# ---------- MAIN LOOP ----------
if __name__ == "__main__":
    greeting()
    print("To open web apps type 'web', then enter the web name\n")

    while True:
        a = input("\nYou : ")

        if a.lower() == "bye":
            speak("Thanks for using chatbot robot, please visit again")
            break

        elif "web" in a.lower():
            a = input("\nYou : ")
            b = f"www.{a}.com"
            print(f"Bot : Opening {a}")
            speak(f"Opening {a}")
            webbrowser.open(b)
            continue

        elif "time" in a.lower():
            now = datetime.now()
            TIME = f"{now.hour} hour, {now.minute} minute, {now.second} second"
            print(TIME)
            speak(TIME)
            continue

        elif "date" in a.lower():
            now = datetime.now()
            date = f"date {now.day}, month {now.month}, year {now.year}"
            print(date)
            speak(date)
            continue

        elif "vs code" in a.lower():
            speak("Opening Visual Studio Code")
            os.startfile("C:\\Users\\JNV\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")

        elif "play game" in a.lower():
            speak("Starting a random game.")
            play_random_game()

        else:
            response = get_ai_response(a)
            clean_response = clean_text(response)
            print(f"\nBot : {clean_response}")
            speak(clean_response)
