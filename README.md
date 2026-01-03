# Hotel_Booking_System
Simple AI agent for automatic hotel booking

# Hotel Booking System (AI Agent)

## Project Description
This project demonstrates a simple AI agent that automatically books a hotel room based on user preferences such as city and budget. The system follows an agent-based architecture and uses mocked hotel data.

## Agent Architecture
User → Planner → Tool Executor → Decision Engine → Booking → Confirmation

## Steps Followed

### Step 1: Collect User Preferences
The agent takes user input such as city and budget.

### Step 2: Validate Input
The input is validated to ensure the city is not empty and the budget is greater than zero.

### Step 3: Search Hotels
The agent searches hotels from a mocked dataset based on the given city.

### Step 4: Check Availability and Price
Hotels with available rooms and within the user’s budget are filtered.

### Step 5: Select Best Hotel
The best hotel is selected based on the highest rating.

### Step 6: Book Room
The booking is simulated by reducing the available room count.

### Step 7: Send Confirmation
A booking confirmation message is returned to the user.

## Assumptions
- Hotel data is mocked
- Payment is simulated
- No real APIs or databases are used

## How to Run
1. Open the folder in VS Code

