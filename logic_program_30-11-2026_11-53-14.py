# A short script to make your words "echo" by duplicating characters!

# Ask the user to type a word
user_word = input("Enter a short word (e.g., 'hello'): ")

# Print a fun heading
print("\n--- Your Word Echoes ---")

# Loop through each letter in the word
for character in user_word:
    # Print each character duplicated
    # Example: if 'h', it prints 'hh'
    print(character * 2)

# Add a separator line
print("--------------------")

# Now, print the entire word duplicated
# Example: if 'hello', it prints 'hellohello'
print(user_word * 2)

# A closing message
print("\n--- Echo Complete! ---")
