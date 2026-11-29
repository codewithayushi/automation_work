```python
# Python Pet Name Generator - A unique script for beginners!

import random # We need this module to pick random items from a list

# Welcome message for the user
print("Welcome to the Mystical Pet Name Generator!\n")
print("We'll help you find a magical name for your imaginary companion.")

# Ask the user for a starting word (like their favorite color or animal)
user_input_word = input("Enter a word you like (e.g., a color, animal, or feeling): ").strip().lower()

# Define lists of prefixes and suffixes for names
# These are just example lists; you can add many more!
prefixes = [
    "Whisper", "Moon", "Sun", "Star", "Cloud", "Shadow", "River", "Spark",
    "Glimmer", "Frost", "Spirit", "Echo", "Dream", "Iron", "Gold", "Silver",
    "Wind", "Leaf", "Stone", "Bright", "Dark", "Dawn", "Night", "Azure",
    "Crimson", "Jade", "Ruby", "Ember", "Bloom", "Thorn", "Mist", "Wave"
]

suffixes = [
    "paw", "fang", "whisker", "tail", "wing", "heart", "gem", "song",
    "chaser", "runner", "dancer", "glider", "keeper", "walker", "spinner",
    "weaver", "gazer", "dreamer", "whisperer", "watcher", "speaker",
    "claw", "hide", "pelt", "scale", "fin", "horn", "tooth", "mane",
    "glow", "blaze", "root", "thorn", "petal", "dew", "gale", "shard"
]

# Randomly pick a prefix and a suffix from our lists
chosen_prefix = random.choice(prefixes)
chosen_suffix = random.choice(suffixes)

# Combine them with the user's word to create a unique name
# We'll capitalize the first letter of the user's word if it's not empty
if user_input_word:
    # Capitalize only the first letter of the user's word
    capitalized_user_word = user_input_word[0].upper() + user_input_word[1:]
else:
    # If the user didn't enter anything, just use a default placeholder
    capitalized_user_word = "Mystic"

# Formulate the final pet name using an f-string (formatted string literal)
# f-strings are a great way to embed variables directly into strings
generated_pet_name = f"{chosen_prefix}{capitalized_user_word}{chosen_suffix}"

# Print the generated name to the user
print(f"\nBehold! Your magnificent pet could be named: {generated_pet_name}!")

print("\n(Hint: Run the script again to generate a different name!)")
```
