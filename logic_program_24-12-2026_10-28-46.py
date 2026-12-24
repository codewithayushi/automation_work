```python
# The Mood-Reading Robot (A unique script for beginners)

print("Hello! I am Robo-Mood, your personal digital companion.")

# Ask the user for their name and favorite color
name = input("What is your name? ")
color = input("What is your current favorite color? ")

# Calculate "mood energy" based on the length of their name and color
energy_score = (len(name) + len(color)) * 7

# Determine a "robot fortune" based on the score
if energy_score > 50:
    robot_message = "Your creativity is through the roof today! Go build something awesome."
elif energy_score > 30:
    robot_message = "You have a balanced, steady vibe. Perfect for learning something new."
else:
    robot_message = "Low energy detected. Time for a stretch, a snack, and a deep breath!"

# Print the personalized result
print("\n--- ROBOT DIAGNOSTIC COMPLETE ---")
print(f"Analyzing user: {name.upper()}")
print(f"Vibe Score: {energy_score}/100")
print(f"Robot Advice: {robot_message}")
print("---------------------------------")
```
