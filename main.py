nights = int(input("Enter how many nights you will be staying at the hotel."))
days = int(input("Enter how many days you will be using the car."))
dates = int(input("Enter how many days you will will be visiting the city."))
def hotel(nights):
    return 70*nights
def car(days):
    return 30*days
def city(dates):
    return 200*dates
hotel(nights)
car(days)
city(dates)
cost = (hotel(nights))+(car(days))+(city(dates))
print(cost)