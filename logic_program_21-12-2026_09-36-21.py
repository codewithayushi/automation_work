```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see your daily quest.

print("--- Welcome to the Daily Quest Generator ---")
energy = input("How is your energy today? (low / medium / high): ").lower()

if energy == "low":
    print("Quest: Make a cup of tea and watch the clouds.")
elif energy == "medium":
    print("Quest: Learn one new Python keyword today.")
elif energy == "high":
    print("Quest: Build a small app and conquer the coding world!")
else:
    print("Mysterious energy detected! Your quest is to take a nap.")
```
