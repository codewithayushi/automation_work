```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what magic number appears.

print("--- The Secret Mood-Ring Generator ---")

# Ask the user for their favorite color
color = input("What is your favorite color? ").strip().lower()

# Calculate a "magic number" based on the length of the color name
magic_number = len(color) * 7

# Give a fun, unique result based on the math
print(f"\nProcessing '{color}'...")
print(f"Your energy level today is exactly {magic_number}%!")

if magic_number > 35:
    print("Status: Supercharged and ready to conquer the day! 🚀")
else:
    print("Status: Chill vibes only. Time for a coffee/tea. ☕")
```
