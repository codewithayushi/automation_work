```python
# A magical fortune cookie generator for beginners!
import random

# A list of possible fortunes
fortunes = [
    "Today is your day to master a new Python skill!",
    "A bug in your code will soon lead to a brilliant discovery.",
    "Coffee will soon be converted into working code.",
    "Your future programs will run on the first try (eventually).",
    "An exciting coding adventure is just around the corner.",
]

print("🥠 Welcome to the Python Fortune Cookie Generator! 🥠")
name = input("What is your name, traveler? ")

# Pick a random fortune from our list
my_fortune = random.choice(fortunes)

print(f"\nHello, {name}! Your fortune is:")
print(f"✨ '{my_fortune}' ✨")
print("Keep coding and have a wonderful day!")
```
