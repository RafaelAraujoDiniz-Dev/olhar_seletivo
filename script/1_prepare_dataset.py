import os
import urllib.request
import zipfile
from pycocotools.coco import COCO

# ================================
# Configurações
# ================================
dataset_dir = "coco"
images_dir = os.path.join(dataset_dir, "images/val2017")
labels_dir = os.path.join(dataset_dir, "labels/val2017")
annotations_file = os.path.join(dataset_dir, "annotations/instances_val2017.json")

os.makedirs(images_dir, exist_ok=True)
os.makedirs(labels_dir, exist_ok=True)

# ================================
# 1. Baixar arquivos (imagens + anotações)
# ================================
urls = {
    "val2017.zip": "http://images.cocodataset.org/zips/val2017.zip",
    "annotations_trainval2017.zip": "http://images.cocodataset.org/annotations/annotations_trainval2017.zip"
}

for filename, url in urls.items():
    filepath = os.path.join(dataset_dir, filename)
    if not os.path.exists(filepath):
        print(f"📥 Baixando {filename}...")
        urllib.request.urlretrieve(url, filepath)
        print(f"✅ {filename} baixado!")
    else:
        print(f"➡️ {filename} já existe, pulando download.")

# ================================
# 2. Extrair arquivos
# ================================
def unzip_file(zip_path, extract_to):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)

if not os.listdir(images_dir):
    unzip_file(os.path.join(dataset_dir, "val2017.zip"), os.path.join(dataset_dir, "images"))
    print("✅ Imagens extraídas!")
else:
    print("➡️ Imagens já extraídas.")

if not os.path.exists(annotations_file):
    unzip_file(os.path.join(dataset_dir, "annotations_trainval2017.zip"), dataset_dir)
    print("✅ Anotações extraídas!")
else:
    print("➡️ Anotações já extraídas.")

# ================================
# 3. Converter COCO para YOLO
# ================================
print("🔄 Convertendo COCO → YOLO...")

coco = COCO(annotations_file)
categories = coco.loadCats(coco.getCatIds())
cat_map = {cat['id']: i for i, cat in enumerate(categories)}  # mapeia category_id → índice YOLO

for img_id in coco.getImgIds():
    ann_ids = coco.getAnnIds(imgIds=img_id)
    anns = coco.loadAnns(ann_ids)
    img = coco.loadImgs(img_id)[0]

    file_name = os.path.splitext(img["file_name"])[0] + ".txt"
    label_path = os.path.join(labels_dir, file_name)

    with open(label_path, "w") as f:
        for ann in anns:
            if ann.get("iscrowd"):  # ignora anotações de crowd
                continue

            x, y, w, h = ann["bbox"]
            x_center = (x + w / 2) / img["width"]
            y_center = (y + h / 2) / img["height"]
            w /= img["width"]
            h /= img["height"]

            class_id = cat_map[ann["category_id"]]
            f.write(f"{class_id} {x_center} {y_center} {w} {h}\n")

print("✅ Conversão concluída!")
print(f"📂 Labels salvos em: {labels_dir}")
