# agent.py

# Mock hotel data
hotels = [
    {"name": "Grand Palace", "city": "Bangalore", "price": 4500, "rooms": 3, "rating": 4.5},
    {"name": "City Inn", "city": "Bangalore", "price": 3000, "rooms": 0, "rating": 4.0},
    {"name": "Luxury Stay", "city": "Bangalore", "price": 7000, "rooms": 5, "rating": 4.8}
]

def hotel_booking_agent(city, budget):
    if not city or budget <= 0:
        return "Invalid input"

    available_hotels = []
    for hotel in hotels:
        if hotel["city"] == city and hotel["rooms"] > 0 and hotel["price"] <= budget:
            available_hotels.append(hotel)

    if not available_hotels:
        return "No hotel available within budget"

    best_hotel = available_hotels[0]
    for hotel in available_hotels:
        if hotel["rating"] > best_hotel["rating"]:
            best_hotel = hotel

    best_hotel["rooms"] -= 1

    return f"""
Booking Confirmed!
Hotel : {best_hotel['name']}
City  : {best_hotel['city']}
Price : ₹{best_hotel['price']}
Rating: {best_hotel['rating']}
"""
