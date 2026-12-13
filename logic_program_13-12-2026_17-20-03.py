```python
# A tiny mood-reading script for Python beginners!
# Type your name and answer the question to see your fortune.

print("--- The Digital Crystal Ball ---")

# Get user input
name = input("What is your name? ")
color = input("What is your favorite color (lowercase)? ")

# Make a decision based on the input
if color == "blue":
    mood = "calm and ready to code!"
elif color == "red":
    mood = "energetic and unstoppable!"
elif color == "green":
    mood = "growing smarter every second!"
else:
    mood = "mysterious and full of surprises!"

# Print the final personalized message
print("\nHello, " + name + "!")
print("Your aura today is: " + mood)
```
