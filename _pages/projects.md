---
layout: default
title: projects
permalink: /projects/
description: 의료 영상과 딥페이크 탐지를 중심으로 한 프로젝트와 Kaggle 기록
nav: true
nav_order: 2
---

<img class="pf-banner" src="{{ '/assets/img/banner.svg' | relative_url }}" alt="" width="1600" height="320">
<div class="pf">
{% include_relative _sidebar.liquid %}
<div class="pf-main">

<h1>Projects</h1>
<p class="lead">의료 영상과 딥페이크 탐지를 중심으로 한 프로젝트와 Kaggle 기록</p>

<div class="projects">
  {% assign sorted_projects = site.projects | sort: "importance" %}
  <div class="row row-cols-1 row-cols-md-2">
  {% for project in sorted_projects %}
    <div class="col">
  <a href="{{ project.redirect }}">
    <div class="card h-100 hoverable">
      <div class="card-body">
        <h2 class="card-title">{{ project.title }}</h2>
        <p class="card-text">{{ project.description }}</p>
        <img src="https://img.shields.io/github/stars/{{ project.repo }}?style=social" alt="GitHub stars" height="20">
      </div>
    </div>
  </a>
</div>
  {% endfor %}
  </div>
</div>

{% capture hf %}

## PyPI

<div class="pf-table" markdown="1">

| 패키지                                                       | 설치                    | 내용                                                                  |
| ------------------------------------------------------------ | ----------------------- | --------------------------------------------------------------------- |
| [deepclip](https://pypi.org/project/deepclip/) v1.5.0        | `pip install deepclip`  | 이미지·영상 위조 판별 + 부위별 흔적 점수 20개, AI 에이전트용 MCP 서버 |
| [deepguard](https://pypi.org/project/deepguard/) v2.0.1 (팀) | `pip install deepguard` | MS-Eff-GCViT 딥페이크 탐지 (B0 속도형, B5 정확도형)                   |

</div>

## Hugging Face

[huggingface.co/KoreaPeter](https://huggingface.co/KoreaPeter)

모델 8개 최근 30일 다운로드 **215,927** · 데이터셋 2개 6,380 (2026-12-29 기준)

<div class="pf-table" markdown="1">

| 모델                                                                                                             | 구조                     | 학습 데이터     | 다운로드 (30일) |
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

데이터셋: [FF++ 위조 흔적 어노테이션](https://huggingface.co/datasets/KoreaPeter/faceforensics-c23-forgery-annotation) (30일 다운로드 5,429) 외 1개

데모: [이미지 탐지](https://huggingface.co/spaces/KoreaPeter/DeepFake-Image-Detection) · [영상 탐지](https://huggingface.co/spaces/KoreaPeter/DeepFake-Video-Detection) · [XAI 시각화](https://huggingface.co/spaces/KoreaPeter/DeepFake-Detection-XAI) · [DeepClip](https://huggingface.co/spaces/KoreaPeter/DeepClip)
{% endcapture %}
{{ hf | markdownify }}

{% capture kaggle %}

## Kaggle

[kaggle.com/seoyunje](https://www.kaggle.com/seoyunje)

### Competitions Expert

Silver 1 · Bronze 2 · 최고 순위 3,314 / 217,535 (상위 1.5%)

<div class="pf-table" markdown="1">

| 대회                                          | 주최                   | 내용                                                           | 결과                                  |
| --------------------------------------------- | ---------------------- | -------------------------------------------------------------- | ------------------------------------- |
| HMS – Harmful Brain Activity Classification   | Harvard Medical School | 중환자실 환자의 EEG와 스펙트로그램으로 6가지 유해 뇌 활동 분류 | **Silver** · 57 / 2,767 (상위 2.06%)  |
| Detect Behavior with Sensor Data              | Child Mind Institute   | 손목 착용 센서 시계열로 신체 중심 반복 행동(BFRB) 탐지         | **Bronze** · 206 / 2,657 (상위 7.75%) |
| Enefit – Predict Energy Behavior of Prosumers | Eesti Energia (Enefit) | 기상 예보와 전력 단가로 태양광 프로슈머의 발전·소비량 예측     | **Bronze** · 253 / 2,731 (상위 9.26%) |

</div>

### Notebooks Expert

Gold 1 · Bronze 30 · 최고 순위 495 / 60,606 (상위 0.8%)

<div class="pf-table" markdown="1">

| 노트북                                        | 내용                                                       | 결과                    |
| --------------------------------------------- | ---------------------------------------------------------- | ----------------------- |
| GAN with tabular data                         | 정형 데이터 합성과 불균형 데이터 증강을 위한 GAN 구현·분석 | **Gold** · 143 upvotes  |
| AES-2 \| LGBM Starter                         | 텍스트 특징 추출과 LightGBM baseline                       | **Bronze** · 44 upvotes |
| CMI2025 \| Sensor Data Analysis with Spectrum | 다축 센서 신호의 주파수 스펙트럼 분석과 특징 추출          | **Bronze** · 38 upvotes |

</div>

{% endcapture %}
{{ kaggle | markdownify }}

</div>
</div>
