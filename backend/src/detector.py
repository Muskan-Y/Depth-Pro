from ultralytics import YOLO

detector = YOLO("backend/models/yolov8n.pt")

def detect_objects(image_path: str):
    results = detector(image_path)[0]
    boxes = results.boxes.xyxy.cpu().numpy()
    classes = results.boxes.cls.cpu().numpy()
    return boxes, classes
