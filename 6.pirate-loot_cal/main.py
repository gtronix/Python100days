#!/usr/bin/env python3

def calculate_loot():
    loot = {
        'gold': 0,
        'jewels': 0,
        'artifacts': 0
    }

    while True:
        item = input("Enter the type of loot (gold, jewels, artifacts) or 'done' to finish: ").lower()
        if item == 'done':
            break
        elif item in loot:
            amount = int(input(f"How much {item} did you find? "))
            loot[item] += amount
        else:
            print("Invalid loot type. Try again.")

    total_value = loot['gold'] * 100 + loot['jewels'] * 500 + loot['artifacts'] * 1000
    print(f"Total loot value: {total_value}")

calculate_loot()
