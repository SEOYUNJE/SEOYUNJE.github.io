---
layout: default
title: cv
permalink: /cv/
nav: true
nav_order: 3
---

<img class="pf-banner" src="{{ '/assets/img/banner.svg' | relative_url }}" alt="" width="1600" height="320">
<div class="pf">
{% include_relative _sidebar.liquid %}
<div class="pf-main">

<h1>CV</h1>
<p>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" target="_blank" rel="noopener">Open in New Tab</a>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" download>Download</a>
</p>
<object data="{{ '/assets/pdf/cv.pdf' | relative_url }}#pagemode=none" type="application/pdf" width="100%" style="aspect-ratio: 210 / 297">
  <p>이 브라우저에서는 미리보기가 안 돼요. 위의 버튼으로 열어주세요.</p>
</object>
</div>
</div>
<style>
  .pf-btn {
    display: inline-block;
    margin-right: 0.5rem;
    padding: 0.5rem 1rem;
    border: 1px solid var(--global-theme-color);
    border-radius: 6px;
  }
  .pf-btn:hover {
    background: var(--global-theme-color);
    color: var(--global-bg-color);
    text-decoration: none;
  }
</style>
