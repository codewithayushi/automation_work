```python
# A tiny ASCII Art Mood Generator for beginners!
import random

# List of possible moods (represented by ASCII faces)
moods = ["(•̀ᴗ•́)و Yay!", "(¯―¯) Meh.", "(╯°□°)╯ Ha! Hacker mode.", "(◍•ω•◍) Peaceful."]

# Ask the user for their name
name = input("What is your name? ")

# Pick a random mood
todays_mood = random.choice(moods)

# Print a personalized, unique greeting
print(f"\nHello, {name}! Your cosmic vibe right now is:")
print(todays_mood)
```
