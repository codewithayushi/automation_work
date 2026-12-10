```python
# A simple "Mood Ring" simulator for beginners.
# It asks for your name and favorite color, then tells you your "virtual mood".

print("--- Welcome to the Digital Mood Ring! ---")

# Get user input
name = input("What is your name? ")
color = input("What is your favorite color (lowercase)? ")

# Determine mood based on the color using conditional statements
if color == "red":
    mood = "energetic and ready to conquer the world!"
elif color == "blue":
    mood = "calm, cool, and collected."
elif color == "green":
    mood = "growing, creative, and full of life."
elif color == "yellow":
    mood = "sunshiny, happy, and optimistic!"
else:
    mood = "mysterious and wonderfully unpredictable."

# Display the personalized result
print("\n" + "~" * 40)
print(f"Hello, {name.capitalize()}!")
print(f"Based on the color {color}, your current vibe is:")
print(f"--> {mood}")
print("~" * 40)
```
