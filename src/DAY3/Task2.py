
temperatures = [22, 24, 25, 28, 30, 29, 27, 26, 24, 22]


first_reading = temperatures[0]
last_reading = temperatures[-1]


afternoon_peak = temperatures[3:6]


last_three_hours = temperatures[-3:]


print("Temperature Readings Analysis")
print(f"First Reading: {first_reading}")
print(f"Last Reading: {last_reading}")
print(f"Afternoon Peak Readings: {afternoon_peak}")
print(f"Last 3 Hours Readings: {last_three_hours}")
