#!/usr/bin/env python3
import random

def choice():
    print("Choose your language:")
    print("1.English")
    print("2.French")
    choice = input("Your choice is: ")
    if choice == "1":
        return "english.txt"

    elif choice == "2":
        return "french.txt"
    else:
        return choice()

lang = choice()

with open(lang, 'r') as f:
    words = f.readlines()

word = random.choice(words)[:-1]

allowed_errors = 10
guesses = []
done = False

while not done:
    for letter in word:
        if letter.lower() in guesses:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print("")

    guess = input(f"Allowed Errors Left {allowed_errors}, Next Guess: ")
    guesses.append(guess.lower())
    if guess.lower() not in word.lower():
        allowed_errors -= 1
        if allowed_errors == 0:
            break

    done = True
    for letter in word:
        if letter.lower() not in guesses:
            done = False

if done:
    print(f"You found the word! It was {word}!")
else:
    print(f"Game Over! The word was {word}!")
