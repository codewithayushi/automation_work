```python
# A tiny mood-reading script for Python beginners!
# Type your name and answer the question to see your fortune.

print("--- The Terminal Oracle ---")

# Get user input
name = input("What is your name? ")
color = input("What is your favorite color? (e.g., blue, red, green): ")

# Make the color lowercase so it matches our checks easily
color = color.lower()

# Give a unique response based on their favorite color
print("\nAnalyzing the cosmos...")

if color == "blue":
    print(f"Hello, {name}! Blue means you are calm, creative, and ready to learn.")
elif color == "red":
    print(f"Greetings, {name}! Red shows you have high energy and bold ideas.")
elif color == "green":
    print(f"Ah, {name}. Green indicates a fresh start and a natural curiosity.")
else:
    # A fun default message for any other color
    print(f"Fascinating, {name}! '{color.capitalize()}' is a rare and mysterious choice.")

print("Tip: You just used variables, input, and conditional statements!")
```
