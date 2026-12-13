from ultralytics import YOLO
model = YOLO("yolov8s.pt")
model.train(
    data="data.yaml",
     epochs=20,
    
    batch=4,
    optimizer="AdamW",
    lr0=0.001,
    workers=0,
    device=0,
    project="runs",
    name="tank_yolov8s",
    )