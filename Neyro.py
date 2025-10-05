"""from ultralytics import YOLO

# Load a model
model = YOLO("yolo11n.yaml")  # build a new model from YAML
print("11111111")
model = YOLO("yolo11n.pt")  # load a pretrained model (recommended for training)
print("22222222")
model = YOLO("yolo11n.yaml").load("yolo11n.pt")  # build from YAML and transfer weights
print("33333333")

# Train the model
results = model.train(data="C:\Users\Pika4ka\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\ultralytics\cfg\datasets\data.yaml", epochs=100, imgsz=640)
print("444444444")"""

"""from ultralytics import YOLO

model = YOLO("best.pt")
results = model(source="C:/Users/Pika4ka/Python/Photos/qt", show=True, conf=0.2, save=True)

# Проверить наличие конкретного класса
target_class = "person"  # замените на нужный класс

found_target = False
for r in results:
    boxes = r.boxes
    if boxes is not None:
        for box in boxes:
            class_id = int(box.cls)
            class_name = model.names[class_id]
            if class_name == target_class:
                found_target = True
                print(f"Найден целевой класс: {target_class}")
                break

if found_target:
    print("Целевой класс обнаружен!")
else:
    print("Целевой класс не обнаружен")"""

from ultralytics import YOLO

model = YOLO("First_version.pt")

result=model(source="/Dataset",show=True,conf=0.5,save=True)