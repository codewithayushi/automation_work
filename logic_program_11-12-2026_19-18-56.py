```python
# A tiny ASCII Art Generator for beginners!
# This script turns your favorite word into a personalized greeting.

# Ask the user for their name
name = input("What is your name? ")

# Ask for their favorite animal/thing
favorite_thing = input("What is your favorite animal or hobby? ")

# Create a unique, personalized banner using string multiplication
banner_border = "~*~" * 12

print("\n" + banner_border)
print(f"  HELLO, {name.upper()}! Welcome to Python!  ")
print(f"  May your day be filled with many {favorite_thing}s! ")
print(banner_border + "\n")
```
