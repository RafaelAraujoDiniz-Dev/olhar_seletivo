import os
from PIL import Image

images_dir = "outputs"  # pasta com imagens do YOLO
pdf_path = "Resultados_YOLO.pdf"

# Listar imagens
img_files = [f for f in os.listdir(images_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
img_files.sort()

# Abrir imagens e converter para RGB
images = []
for img_file in img_files:
    img_path = os.path.join(images_dir, img_file)
    img = Image.open(img_path).convert("RGB")
    images.append(img)

# Salvar todas as imagens em um PDF
if images:
    images[0].save(pdf_path, save_all=True, append_images=images[1:])
    print(f"✅ PDF gerado com sucesso: {os.path.abspath(pdf_path)}")
else:
    print("⚠️ Nenhuma imagem encontrada na pasta.")
