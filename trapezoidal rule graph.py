import matplotlib.pyplot as plt

time = []
velocity = []

with open("velocities.txt", "r") as file:
    for line in file:
        if line.strip() == "":
            continue
        t, v = map(float, line.strip().split())
        time.append(t)
        velocity.append(v)

distance = [0]

for i in range(1, len(time)):
    dt = time[i] - time[i - 1]
    avg_velocity = (velocity[i] + velocity[i - 1]) / 2
    delta_distance = dt * avg_velocity
    distance.append(distance[-1] + delta_distance)

    print(f"Time: {time[i]}, Velocity: {velocity[i]}, Distance: {distance[-1]}")


plt.plot(time, distance, label='Distance Traveled', color='green')
plt.xlabel('Time (s)')
plt.ylabel('Distance (m)')
plt.title('Distance vs. Time (Trapezoidal Rule)')
plt.grid(True)
plt.legend()
plt.show()