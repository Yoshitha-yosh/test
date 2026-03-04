import math

SERVICE_TIME_SECONDS = 20
COUNTERS = 1

def calculate_waiting_time(people_count):
    service_rate = (60 / SERVICE_TIME_SECONDS) * COUNTERS

    if service_rate == 0:
        return 0, 0

    waiting_time = math.ceil(people_count / service_rate)

    return round(service_rate, 2), waiting_time