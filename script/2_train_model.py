from ultralytics import YOLO

# carregar modelo pré-treinado
model = YOLO("yolov8n.pt")

# treinar só com person e car
model.train(
    data="data.yaml",
    epochs=20,
    imgsz=640,
    batch=8
)
