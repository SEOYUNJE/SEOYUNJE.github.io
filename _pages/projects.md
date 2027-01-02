---
layout: default
title: projects
permalink: /projects/
description: Projects and Kaggle record of Yunje Seo
nav: true
nav_order: 1
---

{% include_relative _hero.liquid title="Projects" %}

<ul class="sp-projects">
{% assign sorted_projects = site.projects | sort: "importance" %}
{% for project in sorted_projects %}
  <li>
    <div class="sp-title">
      <h2><a href="{{ project.redirect }}">{{ project.title }}</a></h2>
      <img src="https://img.shields.io/github/stars/{{ project.repo }}?style=social" alt="GitHub stars" height="20">
      <ul class="sp-tags" aria-label="topics" lang="en">
        {% for topic in project.topics %}
          <li>{{ topic }}</li>
        {% endfor %}
      </ul>
    </div>
    <p lang="en">{{ project.description | escape }}</p>
  </li>
{% endfor %}
</ul>

{% capture hf %}

## PyPI Packages

<div class="pf-table" markdown="1">

| Package                                                    | Install                 | About                                                                                                                         |
| ---------------------------------------------------------- | ----------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 📦 [deepclip](https://pypi.org/project/deepclip/) v1.5.0   | `pip install deepclip`  | Shows where and how a face was forged: fake probability and 20 region-level artifact scores, with an MCP server for AI agents |
| 📦 [deepguard](https://pypi.org/project/deepguard/) v2.0.1 | `pip install deepguard` | Deepfake detection for images and videos with multi-scale GCViT: B0 for speed, B5 for accuracy                                |

</div>

## MCP Servers & Plugin

<div class="pf-table" markdown="1">

| Type                  | Name                                                                     | Setup                                                                              | About                                                               |
| --------------------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| 🖥️ Local MCP server   | [deepclip-mcp](https://github.com/SEOYUNJE/DeepClip#-claude-code-plugin) | `uv tool install "deepclip[mcp]"`                                                  | Checks local images and videos on your machine; nothing is uploaded |
| 🌐 Remote MCP server  | [DeepClip Space](https://huggingface.co/spaces/KoreaPeter/deepclip)      | `https://koreapeter-deepclip.hf.space/gradio_api/mcp/`                             | Runs the same checks on public media URLs; no install, no sign-in   |
| 🔌 Claude Code plugin | [deepclip](https://github.com/SEOYUNJE/DeepClip#-claude-code-plugin)     | `/plugin marketplace add SEOYUNJE/DeepClip`<br>`/plugin install deepclip@deepclip` | Bundles both servers with two skills: face-forgery scan and report  |

</div>

## Hugging Face

[huggingface.co/KoreaPeter](https://huggingface.co/KoreaPeter)

**215,927** downloads across 8 models in the last 30 days (as of 2026-12-29)

<div class="pf-table" markdown="1">

| Model                                                                                                            | Architecture             | Training data   | Downloads (30d) |
| ---------------------------------------------------------------------------------------------------------------- | ------------------------ | --------------- | --------------- |
| [ms-eff-gcvit-deepfake-b0-kodf](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b0-kodf)                 | MS-Eff-GCViT B0          | KoDF            | 31,137          |
| [ms-eff-gcvit-deepfake-b5-kodf](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b5-kodf)                 | MS-Eff-GCViT B5          | KoDF            | 29,411          |
| [ms-eff-gcvit-deepfake-b0-ff-plus-plus](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b0-ff-plus-plus) | MS-Eff-GCViT B0          | FaceForensics++ | 28,578          |
| [deepclip_b5](https://huggingface.co/KoreaPeter/deepclip_b5)                                                     | DeepClip · CLIP ViT-L/14 | FaceForensics++ | 27,158          |
| [ms-eff-gcvit-deepfake-b0-celeb-df-v2](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b0-celeb-df-v2)   | MS-Eff-GCViT B0          | Celeb-DF v2     | 26,940          |
| [ms-eff-gcvit-deepfake-b5-celeb-df-v2](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b5-celeb-df-v2)   | MS-Eff-GCViT B5          | Celeb-DF v2     | 26,864          |
| [deepclip_b0](https://huggingface.co/KoreaPeter/deepclip_b0)                                                     | DeepClip · CLIP ViT-B/16 | FaceForensics++ | 23,488          |
| [ms-eff-gcvit-deepfake-b5-ff-plus-plus](https://huggingface.co/KoreaPeter/ms-eff-gcvit-deepfake-b5-ff-plus-plus) | MS-Eff-GCViT B5          | FaceForensics++ | 22,351          |

</div>
{% endcapture %}
{{ hf | markdownify }}

<h3>Live Demos</h3>
<ul class="sp-work sp-demos">
  <li>
    <a href="https://huggingface.co/spaces/KoreaPeter/DeepFake-Image-Detection">
      <img src="{{ '/assets/img/demos/deepguard-image.webp' | relative_url }}" alt="" width="1024" height="544" loading="lazy">
      <span class="sp-cat">Deepfake Detection</span>
      <strong>DeepGuard — Image Deepfake Detection</strong>
      <span class="sp-desc">MS-Eff-GCViT deepfake image detector with 6 domain-specific models covering Asian, Celebrity, and Western faces across Fast (B0) and Pro (B5) variants.</span>
      <span class="sp-chips"><span>MS-Eff-GCViT</span><span>Deepfake Detection</span><span>PyPI</span><span>Hugging Face</span><span>Computer Vision</span></span>
      <span class="sp-more">Open Live Demo →</span>
    </a>
  </li>
  <li>
    <a href="https://huggingface.co/spaces/KoreaPeter/DeepFake-Video-Detection">
      <img src="{{ '/assets/img/demos/deepguard-video.webp' | relative_url }}" alt="" width="1024" height="544" loading="lazy">
      <span class="sp-cat">Deepfake Detection</span>
      <strong>DeepGuard — Video Deepfake Detection</strong>
      <span class="sp-desc">Interactive video deepfake analyzer running frame-level detection with configurable sampling, TTA, and confidence/mean/vote aggregation.</span>
      <span class="sp-chips"><span>Video Forensics</span><span>ZeroGPU</span><span>MS-Eff-GCViT</span><span>Gradio</span><span>PyTorch</span></span>
      <span class="sp-more">Open Live Demo →</span>
    </a>
  </li>
  <li>
    <a href="https://huggingface.co/spaces/KoreaPeter/DeepFake-Detection-XAI">
      <img src="{{ '/assets/img/demos/deepguard-xai.webp' | relative_url }}" alt="" width="1024" height="544" loading="lazy">
      <span class="sp-cat">Explainable AI</span>
      <strong>DeepGuard XAI — Dual-Branch Explainability</strong>
      <span class="sp-desc">Dual-branch explainability demo revealing both local forgery artifacts and global semantic cues behind deepfake predictions.</span>
      <span class="sp-chips"><span>XAI</span><span>GradCAM++</span><span>EigenGradCAM</span><span>Deepfake Forensics</span><span>PyTorch</span></span>
      <span class="sp-more">Open Live Demo →</span>
    </a>
  </li>
</ul>
<p>Also: <a href="https://huggingface.co/spaces/KoreaPeter/DeepClip">DeepClip demo</a></p>

{% capture kaggle %}

## Kaggle

[kaggle.com/seoyunje](https://www.kaggle.com/seoyunje)

### Competitions Expert

Silver 1 · Bronze 2 · Highest rank 3,314 / 217,535 (top 1.5%)

<div class="pf-table" markdown="1">

| Competition                                   | Host                   | About                                                          | Result                               |
| --------------------------------------------- | ---------------------- | -------------------------------------------------------------- | ------------------------------------ |
| HMS – Harmful Brain Activity Classification   | Harvard Medical School | 6 harmful brain activity classes from ICU EEG and spectrograms | **Silver** · 57 / 2,767 (top 2.06%)  |
| Detect Behavior with Sensor Data              | Child Mind Institute   | BFRB detection from wrist-worn sensor time series              | **Bronze** · 206 / 2,657 (top 7.75%) |
| Enefit – Predict Energy Behavior of Prosumers | Eesti Energia (Enefit) | Solar prosumer production and consumption forecasting          | **Bronze** · 253 / 2,731 (top 9.26%) |

</div>

### Notebooks Expert

Gold 1 · Bronze 30 · Highest rank 495 / 60,606 (top 0.8%)

<div class="pf-table" markdown="1">

| Notebook                                      | About                                                                  | Result                  |
| --------------------------------------------- | ---------------------------------------------------------------------- | ----------------------- |
| GAN with tabular data                         | GANs for tabular synthesis and imbalanced-data augmentation            | **Gold** · 143 upvotes  |
| AES-2 \| LGBM Starter                         | Text feature extraction and a LightGBM baseline                        | **Bronze** · 44 upvotes |
| CMI2025 \| Sensor Data Analysis with Spectrum | Spectrum analysis and feature extraction for multi-axis sensor signals | **Bronze** · 38 upvotes |

</div>

{% endcapture %}
{{ kaggle | markdownify }}
