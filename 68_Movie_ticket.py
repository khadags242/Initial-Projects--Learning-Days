# A cinema booking app calculates the ticket cost and booking fee.
# Write a function named calculate_booking(ticket_count) that:
# 1. Calculates ticket cost at ₹250 per ticket.
# 2. Calculates a booking fee:
#   - Fewer than 3 tickets → ₹30
#   - 3 to 5 tickets → ₹50
#   - More than 5 tickets → ₹75
# 3. Returns both the ticket cost and booking fee.
# Then write a second function named calculate_total(ticket_cost, booking_fee) that:
# - Calculates the total booking amount.
# - Returns the total.
# Finally:
# - Ask the user for the number of tickets.
# - Call the first function.
# - Unpack both returned values.
# - Pass those values to the second function.
# - Display ticket cost, booking fee and total amount.


def calculate_booking(ticket_count):
    if ticket_count > 5:
        booking_fee = 75
    elif 3 <= ticket_count <= 5:
        booking_fee = 50
    else:
        booking_fee = 30
    ticket_cost = ticket_count * 250
    return ticket_cost, booking_fee


def calculate_total(ticket_cost, booking_fee):
    total_booking_amount = ticket_cost + booking_fee
    return total_booking_amount


ticket_count = int(input("Please enter the total number of tickets: "))
ticket_cost, booking_fee = calculate_booking(ticket_count)
total = calculate_total(ticket_cost, booking_fee)

print(
    f"Total Ticket cost= {ticket_cost}; Booking Fee= {booking_fee}; Total Amount= {total}"
)
