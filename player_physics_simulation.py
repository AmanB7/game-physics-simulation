gravity = -9.8
position = 0.0
velocity = 15.0
time_step = 0.1
total_frames = 50

print("Starting player physics simulation...\n")

for frame in range(total_frames):
    velocity += gravity * time_step
    position += velocity * time_step

    if position <= 0:
        position = 0
        velocity = 15.0
        print(f"Frame {frame}: Player hit the ground and jumped again.")

    print(f"Frame {frame}: Position = {position:.2f}, Velocity = {velocity:.2f}")