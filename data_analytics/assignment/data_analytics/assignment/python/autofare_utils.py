import math

def calculate_fare(distance_km, waiting_minutes=0):

    fare = 25

    if distance_km > 1.5:
        fare += (distance_km - 1.5) * 13

    fare += waiting_minutes

    return math.ceil(fare)

