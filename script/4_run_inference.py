import os
import cv2
from ultralytics import YOLO

# Configurações
model_path = "runs/detect/train/weights/best.pt"
images_dir = "coco/images/val2017"
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)

# Carregar modelo
model = YOLO(model_path)

# Detectar todas as imagens
for img_file in os.listdir(images_dir):
    if img_file.lower().endswith(('.jpg', '.jpeg', '.png')):
        img_path = os.path.join(images_dir, img_file)
        
        results = model(img_path)  # detecção
        
        # Obter imagem com boxes desenhadas
        img_with_boxes = results[0].plot()
        
        # Salvar imagem
        save_path = os.path.join(output_dir, img_file)
        cv2.imwrite(save_path, cv2.cvtColor(img_with_boxes, cv2.COLOR_RGB2BGR))

print(f"✅ Todas as imagens processadas e salvas em: {os.path.abspath(output_dir)}")