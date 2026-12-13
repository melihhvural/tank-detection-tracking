from ultralytics import YOLO

model = YOLO(r"runs\detect\runs\tank_yolov8s-3\weights\best.pt")
model.predict(source="test/images", device=0, save=True, conf=0.25)