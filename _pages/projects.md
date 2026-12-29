---
layout: default
title: projects
permalink: /projects/
description: 의료 영상과 딥페이크 탐지를 중심으로 한 프로젝트와 Kaggle 기록
nav: true
nav_order: 2
---

<img class="pf-banner" src="{{ '/assets/img/banner.svg' | relative_url }}" alt="">
<div class="pf">
{% include_relative _sidebar.liquid %}
<div class="pf-main">

<h1>Projects</h1>
<p class="lead">의료 영상과 딥페이크 탐지를 중심으로 한 프로젝트와 Kaggle 기록</p>

<div class="projects">
  {% assign sorted_projects = site.projects | sort: "importance" %}
  <div class="row row-cols-1 row-cols-md-2">
  {% for project in sorted_projects %}
    {% include projects.liquid %}
  {% endfor %}
  </div>
</div>

{% capture kaggle %}

## Kaggle

[kaggle.com/seoyunje](https://www.kaggle.com/seoyunje)

### Competitions Expert

Silver 1 · Bronze 2 · 최고 순위 3,314 / 217,535 (상위 1.5%)

| 대회                                          | 주최                   | 내용                                                           | 결과                                  |
| --------------------------------------------- | ---------------------- | -------------------------------------------------------------- | ------------------------------------- |
| HMS – Harmful Brain Activity Classification   | Harvard Medical School | 중환자실 환자의 EEG와 스펙트로그램으로 6가지 유해 뇌 활동 분류 | **Silver** · 57 / 2,767 (상위 2.06%)  |
| Detect Behavior with Sensor Data              | Child Mind Institute   | 손목 착용 센서 시계열로 신체 중심 반복 행동(BFRB) 탐지         | **Bronze** · 253 / 2,731 (상위 9.26%) |
| Enefit – Predict Energy Behavior of Prosumers | Eesti Energia (Enefit) | 기상 예보와 전력 단가로 태양광 프로슈머의 발전·소비량 예측     | **Bronze** · 206 / 2,657 (상위 10%)   |

### Notebooks Expert

Gold 1 · Bronze 30 · 최고 순위 495 / 60,606 (상위 0.8%)

| 노트북                                        | 내용                                                       | 결과                    |
| --------------------------------------------- | ---------------------------------------------------------- | ----------------------- |
| GAN with tabular data                         | 정형 데이터 합성과 불균형 데이터 증강을 위한 GAN 구현·분석 | **Gold** · 143 upvotes  |
| AES-2 \| LGBM Starter                         | 텍스트 특징 추출과 LightGBM baseline                       | **Bronze** · 44 upvotes |
| CMI2025 \| Sensor Data Analysis with Spectrum | 다축 센서 신호의 주파수 스펙트럼 분석과 특징 추출          | **Bronze** · 38 upvotes |

{% endcapture %}
{{ kaggle | markdownify }}

</div>
</div>
