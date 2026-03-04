from fastapi import FastAPI
from detector import detect_people
from queue_logic import calculate_waiting_time
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="QueueSense AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/queue")
def get_queue_status():
    people = detect_people()
    service_rate, waiting_time = calculate_waiting_time(people)

    return {
        "people_in_queue": people,
        "service_rate_per_minute": service_rate,
        "predicted_waiting_time_minutes": waiting_time
    }