---
layout: default
title: about
permalink: /
---

<img class="pf-banner" src="{{ '/assets/img/banner.svg' | relative_url }}" alt="" width="1600" height="320">
<div class="pf">
{% include_relative _sidebar.liquid %}
<div class="pf-main">

<h1>About me</h1>
<p class="lead">의료 영상을 읽고, 왜 그렇게 판단했는지 설명할 수 있는 AI에 관심이 있습니다.</p>

<p>충북대학교 소프트웨어학부 인공지능전공 4학년에 재학 중입니다. 주요 관심 분야는 <b>Medical AI</b>이고, <b>컴퓨터 비전</b>과 <b>딥러닝</b>을 함께 다룹니다.</p>

<p>2026년 7월부터 12월까지 서울대학교 BILab에서 연구 인턴으로 활동했습니다.</p>

<p>흉부 X-ray 질환 분류와 내시경 병변 검출을 다뤄 왔고, 졸업작품 DeepGuard에서는 딥페이크 탐지 모델의 구조 설계와 서빙을 담당했습니다. Hugging Face에 공개한 딥페이크 탐지 모델 8개는 최근 30일 동안 <a href="https://huggingface.co/KoreaPeter">21만 번 넘게 다운로드</a>됐고, Kaggle에서는 Competitions Expert, Notebooks Expert입니다.</p>

<p>자세한 내용은 <a href="{{ '/projects/' | relative_url }}">Projects</a>, 논문 공부는 <a href="{{ '/blog/' | relative_url }}">Paper Study</a>에서 볼 수 있습니다.</p>

<h2>Paper Study</h2>
<ul>
{% for post in site.posts limit: 3 %}
  <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a> · {{ post.date | date: "%Y.%m.%d" }}</li>
{% endfor %}
</ul>
</div>
</div>
