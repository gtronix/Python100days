#!/usr/bin/env python3

pirate_dict = {
    'Ahoy': 'Hello',
    'Avast': 'Stop',
    'Blow me down': 'I am very surprised',
    'Buccaneer': 'Pirate',
    'Davy Jones\' Locker': 'The bottom of the sea',
    'Grog': 'Rum',
    'Jolly Roger': 'Pirate flag',
    'Keelhaul': 'To punish by dragging under the ship',
    'Lubber': 'An incompetent sailor',
    'Scallywag': 'A rascal or rogue',
    'Yarr': 'Yes'
}

def pirate_quiz():
    score = 0
    for term, meaning in pirate_dict.items():
        answer = input(f"What does '{term}' mean? ")
        if answer.lower() == meaning.lower():
            score += 1
            print("Correct!")
        else:
            print(f"Wrong! The correct answer is: {meaning}")

    print(f"Your score is {score}/{len(pirate_dict)}")

pirate_quiz()
