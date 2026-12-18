```python
# A tiny mood-reading script for Python beginners!
import time

print("🤖 Hello human! I am your AI Mood Ring.")
name = input("What is your name? ")

# Ask for their favorite color
color = input(
    f"Nice to meet you, {name}! What is your favorite color right now? "
).lower()

# React based on the color using simple logic
print("\nAnalyzing your aura...")
time.sleep(1)  suspenseful pause

if color == "blue":
    print(f"✨ {name}, you are feeling calm, cool, and creative today.")
elif color == "red":
    print(f"🔥 Wow, {name}! You are full of passion and unstoppable energy.")
elif color == "green":
    print(f"🌱 {name}, you are growing, peaceful, and down-to-earth.")
else:
    print(f"🌈 {name}, you are mysterious and totally unique!")

print("\nHave a wonderful day!")
```
