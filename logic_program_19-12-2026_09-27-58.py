```python
# A tiny ASCII Art Generator for beginners!
# This script turns your favorite word into a secret agent alias.

# 1. Ask the user for their name
name = input("Enter your first name: ")

# 2. Process the input (make it uppercase and find the length)
codename = name.upper()
name_length = len(name)

# 3. Print a stylish, customized greeting
print("\n" + "=" * 30)
print(f"ACCESS GRANTED. Welcome, Agent {codename}!")
print(f"Your security clearance level is: {name_length * 7}")
print("=" * 30)
```
