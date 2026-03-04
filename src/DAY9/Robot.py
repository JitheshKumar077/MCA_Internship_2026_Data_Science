import random

bot_name = input("Enter bot name: ")
target_distance = int(input("Enter distance to target (meters): "))
obstacle_ahead = input("Is there an obstacle ahead? (yes/no): ").lower()

distance_travelled = 0
checkpoints = ["Start"]
speed = 2

while distance_travelled < target_distance:

    detected_distance = random.randint(10, 60)

    if detected_distance <= 50:
        detected_type = random.choice(["human", "object"])

        if detected_type == "human":
            checkpoints.append("Human detected – Waiting")
            continue  # no movement

        else:
            action = random.choice(["Reverse", "Turn Left", "Turn Right"])

            if action == "Reverse":
                step = random.randint(5, 10)
                distance_travelled = max(0, distance_travelled - step)
                checkpoints.append(f"Object detected – Reverse to {distance_travelled}m")

            else:
                checkpoints.append(f"Object detected – {action}")
                # turn does not change distance

    # Resume forward movement
    step = random.randint(5, 15)
    distance_travelled += step
    checkpoints.append(f"Move Forward to {distance_travelled}m")

print("\n------ TRIP SUMMARY ------")
print(f"Bot Name       : {bot_name}")
print(f"Distance       : {distance_travelled}m")
print(f"Checkpoints    : {checkpoints}")
print("--------------------------")