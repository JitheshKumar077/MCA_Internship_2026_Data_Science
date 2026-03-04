import random

# Keeps track of last movement direction
last_direction = "right"

def detect_object():
    objects = ["human", "box", "wall", None]
    return random.choice(objects)

def detect_distance():
    return round(random.uniform(0.3, 4.0), 2)

def move_robot(direction):
    print(f"🤖 Robot moving {direction}")

try:
    print("🔍 Robot scanning environment...\n")

    obj = detect_object()

    if obj is None:
        print("✅ Path is clear")
        move_robot("forward")

    else:
        distance = detect_distance()
        print(f"⚠ Obstacle detected: {obj}")
        print(f"📏 Distance: {distance} meters")

        # Alternate movement logic
        if last_direction == "right":
            new_direction = "left"
        else:
            new_direction = "right"

        move_robot(new_direction)
        last_direction = new_direction

        # Human detection
        if obj == "human":
            print("🛑 Human detected — slowing down")
        else:
            print("⚙ Non-human obstacle detected")

except Exception as e:
    print("🚨 Robot error:", e)

finally:
    print("\n🤖 Robot action cycle completed")
