import matplotlib.pyplot as plt

# Sample weather data
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [30, 32, 31, 29, 28, 27, 26]
humidity = [60, 65, 70, 75, 80, 78, 74]
rainfall = [5, 0, 2, 10, 15, 7, 3]

# Create dashboard with subplots
plt.figure(figsize=(10, 6))

# Temperature plot
plt.subplot(2, 2, 1)
plt.plot(days, temperature, marker='o', color='red')
plt.title("Temperature (°C)")
plt.grid(True)

# Humidity plot
plt.subplot(2, 2, 2)
plt.bar(days, humidity, color='blue')
plt.title("Humidity (%)")

# Rainfall plot
plt.subplot(2, 1, 2)
plt.plot(days, rainfall, marker='s', color='green')
plt.title("Rainfall (mm)")
plt.grid(True)

# Adjust layout
plt.tight_layout()

# Show dashboard
plt.show()