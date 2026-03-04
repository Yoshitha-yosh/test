import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # lightweight model

def detect_people():
    cap = cv2.VideoCapture(0)  # webcam

    ret, frame = cap.read()
    cap.release()

    if not ret:
        return 0

    results = model(frame, conf=0.4)

    people_count = 0

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            if label == "person":
                people_count += 1

    return people_count