---
layout: default
title: cv
permalink: /en/cv/
---

{% include_relative _hero.liquid title="CV" alt="/cv/" alt_lang="ko" alt_label="한국어" %}

<p>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" target="_blank" rel="noopener">Open in New Tab</a>
  <a class="pf-btn" href="{{ '/assets/pdf/cv.pdf' | relative_url }}" download>Download</a>
</p>
<object data="{{ '/assets/pdf/cv.pdf' | relative_url }}#pagemode=none" type="application/pdf" width="100%" style="aspect-ratio: 210 / 297">
  <p>Preview is not available in this browser. Use the buttons above.</p>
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
