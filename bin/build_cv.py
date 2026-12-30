#!/usr/bin/env python3
"""Render assets/pdf/cv.pdf with headless Chromium. Usage: python3 bin/build_cv.py"""

import os
import shutil
import subprocess
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/pdf/cv.pdf"
GH = "https://github.com/"
HF = "https://huggingface.co/KoreaPeter"
KAGGLE = "https://www.kaggle.com/seoyunje"

CSS = """
@page { size: A4; margin: 16mm 17mm 18mm;
  @bottom-left { content: "Last updated: %s"; font: italic 9pt Charter, serif; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font: 9pt Charter, serif; } }
body { font: 10pt/1.35 Charter, "Bitstream Charter", "DejaVu Serif", serif; color: #111; margin: 0; }
a { color: inherit; text-decoration: none; }
header { text-align: right; margin-bottom: 10pt; }
h1 { font-weight: 400; font-size: 24pt; margin: 0 0 4pt; }
h2 { display: flex; align-items: flex-end; gap: 6pt; font-size: 11pt; margin: 12pt 0 6pt; break-after: avoid; }
h2::after { content: ""; flex: 1; border-bottom: 0.8pt solid #111; margin-bottom: 3pt; }
h2 em { font-style: normal; color: #1f6f8b; }
.e { margin-bottom: 7pt; break-inside: avoid; }
.r { display: flex; justify-content: space-between; gap: 12pt; }
.r span:last-child { white-space: nowrap; text-align: right; }
.loc { font-style: italic; color: #1f6f8b; font-size: 9pt; }
.when { font-style: italic; color: #777; font-size: 9pt; }
ul { margin: 3pt 0 0; padding-left: 12pt; }
"""


def heading(title):
    return f"<h2><span><em>{title[:3]}</em>{title[3:]}</span></h2>"


def entry(title, right="", sub="", when="", bullets=()):
    html = f'<div class="e"><div class="r"><b>{title}</b><span class="loc">{right}</span></div>'
    if sub or when:
        html += f'<div class="r"><span>{sub}</span><span class="when">{when}</span></div>'
    if bullets:
        html += "<ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>"
    return html + "</div>"


def link(url, label):
    return f'<a href="{url}">{label}</a>'


def body():
    links = " | ".join([
        link("mailto:seoyunje2001@gmail.com", "seoyunje2001@gmail.com"),
        link("https://seoyunje.github.io", "Website"),
        link(GH + "SEOYUNJE", "GitHub"),
        link(HF, "Hugging Face"),
        link(KAGGLE, "Kaggle"),
    ])
    return "".join([
        f"<header><h1>Yunje <b>Seo</b></h1>{links}</header>",
        heading("Education"),
        entry("Chungbuk National University", "Cheongju, South Korea",
              "B.S. in Software, Artificial Intelligence Major · GPA 4.14 / 4.5", "Mar. 2025 – Feb. 2027 (expected)"),
        entry("Chungbuk National University", "Cheongju, South Korea",
              "Department of Materials Science and Engineering", "2020 – Dec. 2023"),
        heading("Research Experience"),
        entry("BILab, Seoul National University", "Seoul, South Korea", "Research Intern", "Jul. 2026 – Dec. 2026"),
        heading("Research Interests"),
        "<div>Medical Image Analysis, Medical Vision-Language Models, Vision-Language-Action Models, Physical AI for examination and surgical robotics</div>",
        heading("Projects"),
        entry("Explainable Deepfake Detection (DeepGuard)", link(GH + "HanMoonSub/DeepGuard", "GitHub"),
              "Senior Graduation Project | Team Member (AI Engineering)", "Sep. 2025 – Present", [
                  "Designed a Multi-Scale EfficientNet + Global Context ViT architecture for image and video deepfake detection.",
                  "Applied XAI to highlight forgery traces; designed the inference API and model serving.",
              ]),
        entry("DeepClip: Region-Aware Face Forgery Description", link(GH + "SEOYUNJE/DeepClip", "GitHub"),
              "Personal", "", [
                  "CLIP-based model scoring 20 artifacts (4 face regions × 5 types) to explain where and how a face is forged.",
              ]),
        entry("GI Lesion Detection", link(GH + "SEOYUNJE/GI-Lesion-Detection", "GitHub"),
              "Personal", "Nov. 2024 – Mar. 2025", [
                  "Compared 1-stage (YOLO11, RT-DETR, EfficientDet) and 2-stage (Faster R-CNN, Cascade MViTv2) detectors for gastric and colon lesions.",
                  "WBF ensemble: mAP@50 +0.05, mAP@75 +0.075; confidence calibration: mAP@50 0.735 → 0.753.",
                  "RGB superposition preprocessing: mAP@50 0.683 → 0.956, mAP@75 0.334 → 0.897.",
              ]),
        entry("ChestXray Atlas: Hierarchy-Aware Lung Disease Classification", link(GH + "SEOYUNJE/ChestXray-Atlas", "GitHub"),
              "Personal", "Jun. 2024 – Oct. 2024", [
                  "Built a curated CXR dataset of about 60k images (10 disease categories) from NIH and PadChest.",
                  "Designed hierarchical classification with a hybrid CNN-Transformer and Grad-CAM localization.",
                  "Applied lung-field ROI cropping and supervised contrastive pre-training.",
              ]),
        heading("Awards"),
        entry("Kaggle Competitions Expert — 1 Silver, 2 Bronze", link(KAGGLE, "Kaggle")),
        entry("HMS – Harmful Brain Activity Classification [Silver, 57th / 2,767, top 2.06%]", "",
              "Harvard Medical School | EEG classification of 6 harmful brain activity patterns"),
        entry("CMI – Detect Behavior with Sensor Data [Bronze, 206th / 2,657, top 7.75%]", "",
              "Child Mind Institute | Wearable time series for body-focused repetitive behaviors"),
        entry("Enefit – Predict Energy Behavior of Prosumers [Bronze, 253rd / 2,731, top 9.26%]", "",
              "Enefit | Energy consumption and production forecasting"),
        entry("Kaggle Notebooks Expert — 1 Gold, 30 Bronze"),
        heading("Open Source"),
        entry("deepclip — PyPI package", link("https://pypi.org/project/deepclip/", "PyPI"),
              "pip install deepclip · v1.5.0", "", [
                  "Image and video forgery inference with 20 region-level artifact scores.",
                  "MCP server so AI agents can check media for deepfakes, locally or through a hosted endpoint.",
              ]),
        entry("deepguard — PyPI package (team project)", link("https://pypi.org/project/deepguard/", "PyPI"),
              "pip install deepguard · v2.0.1", "", [
                  "Multi-Scale EfficientNet + GCViT deepfake detectors (B0 fast, B5 accurate) for images and videos.",
              ]),
        entry("Hugging Face", link(HF, "KoreaPeter"), "215,927 model downloads in the last 30 days", "as of Dec. 2026", [
            "6 MS-Eff-GCViT models (B0/B5 × KoDF, FaceForensics++, Celeb-DF v2): 165,281 downloads.",
            "2 DeepClip models (B0: CLIP ViT-B/16, B5: CLIP ViT-L/14): 50,646 downloads.",
            "2 datasets, including a FaceForensics++ forgery annotation set (5,429 downloads).",
            "4 Spaces: image detection, video detection, XAI visualization and DeepClip demos.",
        ]),
        heading("Skills"),
        "<ul><li>Language: Python</li><li>Deep Learning: PyTorch, PyTorch Lightning, TensorFlow, timm</li>"
        "<li>Serving: FastAPI, Docker, MCP, PyPI, Hugging Face Spaces</li>"
        "<li>Tooling: Weights &amp; Biases, Git, GitHub</li></ul>",
        heading("Languages"),
        entry("TOEIC 875", sub="Test date", when="Feb. 28, 2026"),
        entry("TEPS 351", sub="Test date", when="Aug. 22, 2026"),
        entry("JLPT N3", sub="Certified", when="Aug. 18, 2026"),
    ])


def main():
    chrome = os.environ.get("CHROME") or shutil.which("chromium") or "/opt/pw-browsers/chromium"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "cv.html"
        page.write_text(f"<meta charset=utf-8><style>{CSS % date.today().strftime('%B %d, %Y')}</style>{body()}")
        subprocess.run([chrome, "--headless", "--no-sandbox", "--no-pdf-header-footer",
                        f"--print-to-pdf={OUT}", page.as_uri()], check=True, capture_output=True)


if __name__ == "__main__":
    main()
