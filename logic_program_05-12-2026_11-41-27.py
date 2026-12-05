```python
# A tiny mood-reading script for Python beginners!
# Type in your current energy level and see what magic Python suggests.

print("--- Welcome to the Code & Coffee Predictor ---")
energy = input("How tired are you right now? (Type: wired, normal, or exhausted): ").lower()

if energy == "wired":
    print("⚡ Whoa! Time to write a chaotic 500-line script with zero comments.")
elif energy == "normal":
    print("☕ Perfect flow state. Let's build a cool text adventure!")
elif energy == "exhausted":
    print("💤 Danger zone. Step away from the keyboard and pet a cat.")
else:
    print("🤖 Error 404: Mood not recognized, but you're doing great anyway!")
```
