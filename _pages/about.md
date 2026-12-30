---
layout: default
title: about
permalink: /
---

<div class="sp-hero sp-about">
  <canvas class="sp-stars" aria-hidden="true"></canvas>
  <div class="sp-planet" aria-hidden="true"></div>
  <div class="sp-hero-inner">
    <div>
      <h1>서윤제</h1>
      <p class="sp-lead">의료 영상을 읽고, 왜 그렇게 판단했는지 설명할 수 있는 AI를 향해 가는 중입니다.</p>
      <p>SEO YUN JE · 충북대학교 소프트웨어학부 인공지능전공 4학년</p>
      <ul class="sp-links">
        <li><a href="https://github.com/SEOYUNJE">GitHub</a></li>
        <li><a href="https://www.kaggle.com/seoyunje">Kaggle</a></li>
        <li><a href="https://huggingface.co/KoreaPeter">Hugging Face</a></li>
        <li>{% al_email_protect_link "seoyunje2001@gmail.com" %}</li>
      </ul>
    </div>
    <img class="sp-porthole" src="{{ '/assets/img/prof_pic.jpg' | relative_url }}" alt="서윤제 프로필 사진" width="430" height="512">
  </div>
</div>

<h2>비행 경로</h2>
<ol class="sp-route">
  <li><time datetime="2020">2020 – 2023.12</time><strong>신소재공학과</strong>충북대학교</li>
  <li><time datetime="2025-03">2025.03 – 2026.12</time><strong>소프트웨어학부 인공지능전공</strong>충북대학교</li>
  <li><time datetime="2026-07">2026.07 – 2026.12</time><strong>BILab 연구 인턴</strong>서울대학교</li>
</ol>

<h2>About me</h2>
<p>충북대학교 소프트웨어학부 인공지능전공 4학년에 재학 중입니다. 주요 관심 분야는 <b>Medical AI</b>이고, <b>컴퓨터 비전</b>과 <b>딥러닝</b>을 함께 다룹니다.</p>

<p>흉부 X-ray 질환 분류와 내시경 병변 검출을 다뤄 왔고, 졸업작품 DeepGuard에서는 딥페이크 탐지 모델의 구조 설계와 서빙을 담당했습니다. Hugging Face에 공개한 딥페이크 탐지 모델 8개는 최근 30일 동안 <a href="https://huggingface.co/KoreaPeter">21만 번 넘게 다운로드</a>됐고, Kaggle에서는 Competitions Expert, Notebooks Expert입니다.</p>

<p>자세한 내용은 <a href="{{ '/projects/' | relative_url }}">Projects</a>, 논문 공부는 <a href="{{ '/blog/' | relative_url }}">Paper Study</a>에서 볼 수 있습니다.</p>

<h2>Paper Study</h2>
<ul class="sp-log">
{% for post in site.posts limit: 3 %}
  <li><time datetime="{{ post.date | date: "%Y-%m-%d" }}">{{ post.date | date: "%Y.%m.%d" }}</time><a href="{{ post.url | relative_url }}">{{ post.title }}</a></li>
{% endfor %}
</ul>
