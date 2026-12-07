```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see your daily companion.

import random

# A list of possible coding companions
companions = ["a sleepy kitten 🐱", "a hyperactive squirrel 🐿️", "a wise old turtle 🐢", "a robotic duck 🦆"]

print("--- The Python Companion Generator ---")
energy = input("How energetic do you feel today? (low/medium/high): ").lower()

# Make a fun decision based on the input
if energy == "high":
    print("Time to code the next big thing!")
    chosen_one = companions[1] # Squirrel
elif energy == "low":
    print("Take it easy, slow and steady wins the race.")
    chosen_one = companions[2] # Turtle
else:
    print("Let's keep a nice, steady pace.")
    # Randomly pick between the kitten and the duck
    chosen_one = random.choice([companions[0], companions[3]])

print(f"Your coding companion for today is: {chosen_one}")
print("Happy coding!")
```
