# Write a function named classify_weather(temperature) that:
# - Accepts a temperature.
# - Returns the temperature supplied.
# - Returns a text status based on these conditions:
# - Below 15°C → "Cold"
#  - 15°C to below 30°C → "Pleasant"
#  - 30°C or above → "Hot"
# Then:
# - Ask the user for the temperature.
# - Call the function.
# - Unpack both returned values into separate variables.
# - Display the temperature and its status.


def classify_weather(temperature):
    if temperature >= 30:
        message = "Hot"
    elif 15 <= temperature < 30:
        message = "Pleasent"
    else:
        message = "Cold"
    return temperature, message


temperature = float(input("Please enter the tenperature: "))
temperature, message = classify_weather(temperature)

print(
    f"The temperature at the moment is {temperature} and therefore it is considered {message}"
)
