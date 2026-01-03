# main.py

from agent import hotel_booking_agent

if __name__ == "__main__":
    city = input("Enter the Prefered City :")
    budget = int(input("Enter your budget :"))

    result = hotel_booking_agent(city, budget)
    print(result)
