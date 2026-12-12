# Aplikasi klasifikasi penyakit daun bayam (EfficientNet-B0, bobot best.pt)
from pathlib import Path
import torch, torch.nn as nn
from torchvision import models, transforms as T
from PIL import Image
import gradio as gr

BASE = Path(__file__).resolve().parent
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

ckpt = torch.load(BASE / "best.pt", map_location="cpu", weights_only=True)
class_names = ckpt["class_names"]
IMG_SIZE = tuple(ckpt["img_size"])

model = models.efficientnet_b0(weights=None)
model.classifier = nn.Sequential(nn.Dropout(0.3), nn.Linear(model.classifier[1].in_features, len(class_names)))
model.load_state_dict(ckpt["model_state_dict"])
model.to(device).eval()

tfm = T.Compose([T.ToTensor(), T.Normalize(ckpt["mean"], ckpt["std"])])

def predict(img):
    if img is None:
        return {}
    img = img.convert("RGB").resize(IMG_SIZE, Image.BILINEAR)
    x = tfm(img).unsqueeze(0).to(device)
    with torch.no_grad():
        p = torch.softmax(model(x), 1)[0].cpu().tolist()
    return {c: float(s) for c, s in zip(class_names, p)}

examples = sorted(str(p) for p in (BASE / "contoh_gambar").glob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png"))

demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil", label="Unggah foto daun bayam"),
    outputs=gr.Label(num_top_classes=len(class_names), label="Hasil klasifikasi"),
    title="Klasifikasi Penyakit Daun Bayam",
    description="EfficientNet-B0 (pretrained ImageNet, fine-tuned) - bobot best.pt. Kelas: " + ", ".join(class_names),
    examples=examples or None,
)

if __name__ == "__main__":
    demo.launch()
