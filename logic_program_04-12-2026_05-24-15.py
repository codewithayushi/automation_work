```python
# A simple "Mood Ring" simulator for beginners.
# It asks for your name and favorite color, then tells you your current vibe!

print("--- Welcome to the Digital Mood Ring! ---")

# Get user input
name = input("What is your name? ")
color = input("What is your favorite color today? (red, blue, green, yellow): ").lower()

# Determine the "mood" based on the color using conditional statements
if color == "red":
    mood = "passionate and energetic! 🔥"
elif color == "blue":
    mood = "calm and thoughtful. 🌊"
elif color == "green":
    mood = "growing and adventurous. 🌿"
elif color == "yellow":
    mood = "bright and cheerful! ⭐"
else:
    mood = "mysterious and unique. ✨"

# Output the result
print("\n" + "~" * 40)
print(f"Reading aura for {name}...")
print(f"Your vibe today is: {mood}")
print("~" * 40)
```
