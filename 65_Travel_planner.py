# A travel app wants to estimate the cost of a trip.
# Write a function named calculate_trip_cost(distance) that:
# 1. Calculates the estimated fuel cost at ₹8 per kilometre.
# 2. Calculates the estimated toll charges:
#   - Distance below 100 km → ₹100
#   - Distance from 100 km to below 300 km → ₹250
#   - Distance 300 km or above → ₹500
# 3. Returns both the fuel cost and toll charges.
# Then:
# - Ask the user for the planned travel distance.
# - Call the function.
# - Unpack the two returned values into separate variables.
# - Display fuel cost and toll charges.


def calculate_trip_cost(distance):
    fuel_cost = distance * 8
    if distance >= 300:
        toll_charges = 500
    elif 100 <= distance < 300:
        toll_charges = 250
    else:
        toll_charges = 100

    return fuel_cost, toll_charges


distance = int(input("Please enter the distance planned to be travelled: "))
fuel_cost, toll_charges = calculate_trip_cost(distance)
trip_cost_total = fuel_cost + toll_charges

print(
    f"Total Trip Cost will be {trip_cost_total} with toll charges being {toll_charges} and fuel charges at {fuel_cost}"
)
