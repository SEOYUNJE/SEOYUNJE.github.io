---
layout: default
title: cv
permalink: /cv/
nav: true
nav_order: 3
---

{% include_relative _hero.liquid title="CV" alt="/en/cv/" alt_lang="en" alt_label="English" %}

<p>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" target="_blank" rel="noopener">Open in New Tab</a>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" download>Download</a>
</p>
<object data="{{ '/assets/pdf/cv.pdf' | relative_url }}#pagemode=none" type="application/pdf" width="100%" style="aspect-ratio: 210 / 297">
  <p>이 브라우저에서는 미리보기가 안 돼요. 위의 버튼으로 열어주세요.</p>
</object>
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
