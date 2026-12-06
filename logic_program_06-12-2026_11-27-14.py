```python
# A simple "Mood Pet" simulator for beginners.
# It uses variables, user input, conditionals, and math!

print("--- Welcome to your Digital Mood Pet! ---")
pet_name = input("What would you like to name your pet? ")

# Let's give the pet a starting happiness level (from 1 to 10)
happiness = 5

print(f"\n{pet_name} is currently looking at you.")
action = input("Type 'feed' to give a snack, or 'play' to throw a ball: ").lower()

if action == "feed":
    happiness += 3
    print(f"Yum! {pet_name} happily munches the snack.")
elif action == "play":
    happiness += 5
    print(f"So much fun! {pet_name} chases the ball in circles.")
else:
    happiness -= 2
    print(f"{pet_name} looks confused and a little bored.")

# Check the final mood using comparison operators
print("\n--- End of Day Report ---")
if happiness >= 7:
    print(f"Status: Ecstatic! {pet_name} loves you very much. ❤️")
elif happiness >= 4:
    print(f"Status: Content. {pet_name} is having a nice day. 🐾")
else:
    print(f"Status: Grumpy. {pet_name} wants more attention tomorrow! 💤")
```
