```python
# A tiny ASCII Art Mood Generator for beginners!
import random

# List of possible moods (emoticons)
moods = ["(•̀ᴗ•́)و", "( ˘ ³˘)♥", "(¬_¬)", "(⊙_☉)", "( ◡‿◡ *)"]

print("Welcome to the Python Mood Crystal!")
name = input("What is your name? ")

# Pick a random mood from the list
current_mood = random.choice(moods)

# Display the result
print(f"\nHello, {name}! Your vibe today is:")
print(f"      {current_mood}      ")
print("Have an awesome day coding!")
```
