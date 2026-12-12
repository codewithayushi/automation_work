```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what magic Python suggests.

print("--- The Terminal Oracle ---")
energy = input("How are you feeling right now? (tired / okay / hyper): ").lower()

if energy == "tired":
    print("💤 Oracle says: Put the keyboard down, grab a blanket, and take a nap.")
elif energy == "hyper":
    print("⚡ Oracle says: Channel that power! Write 100 lines of code right now!")
elif energy == "okay":
    print("☕ Oracle says: Perfect weather for learning a new Python function.")
else:
    print("🤖 Error 404: Emotion not recognized. But you're doing great anyway!")
```
