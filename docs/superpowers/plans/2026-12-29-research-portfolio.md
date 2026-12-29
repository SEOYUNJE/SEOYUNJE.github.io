# Research Portfolio Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** al-folio 포크를 About + Projects + Blog만 있는 연구 포트폴리오로 바꾸고 `develop_blog`의 글 26개를 옮긴다.

**Architecture:** 일회성 Python 스크립트(커밋하지 않음)가 글과 이미지를 변환해 결과물만 커밋한다. 사이트 설정은 직접 수정한다. 검증은 `test/check_site.py`가 빌드 결과를 검사한다.

**Tech Stack:** Jekyll (al-folio v1), Python 3 표준 라이브러리, Playwright(스크린샷)

**Spec:** `docs/superpowers/specs/2026-12-29-research-portfolio-design.md`

## Global Constraints

- 원본: `https://github.com/SEOYUNJE/develop_blog` (읽기 전용 clone)
- `_layouts/`, `_includes/`, `_sass/`, `_scripts/`, `assets/tailwind/` 생성 금지 (`AGENTS.md`)
- 코드는 Python, 주석은 짧게
- 댓글은 넣지 않는다. 이메일 `seoyunje2001@gmail.com`은 `protect_email: true`와 함께 싣는다
- Kaggle 수상과 노트북은 사용자가 준 내용만 싣는다
- 브랜치 `claude/epic-brown-5lypp5`, PR은 만들지 않는다

## Review Focus

1. `_config.yml`의 `external_sources`: 남아 있으면 남의 글이 Blog에 뜬다.
2. 코드 블록 안의 `{{ }}` / `{% %}`: 화면에 원문 그대로 보여야 한다.
3. 닫히지 않은 코드 펜스(로그인 블로그 생성 글): 이후 본문이 코드로 먹히면 안 된다.
4. `/develop_blog/...` 경로: 이미지와 링크에 남으면 안 된다.
5. socials의 더미 값: 아이콘에 `you@example.com`, 아인슈타인 링크가 남으면 안 된다.

---

### Task 1: 글 이전

**Files:**

- Create: `test/check_site.py`, `_posts/*.md`(26), `assets/img/posts/*`
- Delete: 기존 `_posts/*`
- Modify: `.prettierignore` (`_posts/` 추가, 원문 재포맷 방지)

**Interfaces:**

- Produces: `python3 test/check_site.py` (소스 검사), `python3 test/check_site.py _site` (빌드 검사). 실패 시 exit 1.

- [ ] **Step 1: 검사 작성**

````python
assert len(posts) == 26
assert all("/develop_blog/" not in p.read_text() for p in posts)
assert all(Path(src.lstrip("/")).is_file() for src in local_images)
assert all(len(re.findall(r"^\s*```", p.read_text(), re.M)) % 2 == 0 for p in posts)
# _site
assert len(list(site.glob("blog/20*/*/index.html"))) == 26
````

- [ ] **Step 2: 실패 확인** — `python3 test/check_site.py` → `AssertionError` (현재는 데모 글)
- [ ] **Step 3: scratchpad에 변환 스크립트 작성 후 실행**
  - 원본 파일명: `[YYYYMMDD]_[title]_[category]_[thumb]_[description]_[author]`
  - 출력: `_posts/YYYY-MM-DD-<slug>.md`. front matter `layout: post`, `title`, `date`, `categories`(한 개짜리 리스트), `description`(있을 때만)
  - 카테고리 `FASTAPI`는 `FastAPI`로 통일
  - slug 순서(파일명 날짜순): `kmeans-clustering`, `ssh-github`, `git-log`, `first-fastapi-app`, `fastapi-tutorial`, `gc-vit`, `toeic-day1-pronouns`, `fastapi-request`, `toeic-day2-verbs`, `fastapi-response`, `toeic-day5-prepositions`, `api-router`, `pydantic-types`, `python-async`, `fastapi-blog-app`, `bootstrap-ui`, `file-upload`, `http-exception`, `middleware`, `bcrypt`, `user-registration`, `cookie`, `session-middleware`, `login-navbar`, `login-blog-permission`, `redis-session`
  - 본문은 원문 유지. `{{` 또는 `{%`가 있으면 본문 전체를 `{% raw %}`로 감싼다
  - 홀수 개 펜스는 위치를 눈으로 확인해 수정
  - `/develop_blog/img/X` → `/assets/img/posts/X`, 참조하는 파일만 복사
  - 노트북: 코드 셀 → `python` 펜스, `stream`/`text/plain` → `text` 펜스, `image/png` → `assets/img/posts/kmeans-N.png`, HTML/Colab 출력은 버림
- [ ] **Step 4: 통과 확인** — `python3 test/check_site.py` → exit 0
- [ ] **Step 5: 커밋** — `feat: migrate posts from develop_blog`

### Task 2: 사이트를 About + Blog로

**Files:**

- Modify: `_config.yml`, `_pages/about.md`, `_data/socials.yml`, `test/check_site.py`
- Delete: `_pages/`의 `404.md`, `about.md`, `blog.md` 외 전부; `_news/`, `_projects/`, `_books/`, `_teachings/`의 콘텐츠; `.github/workflows/{unit-tests,visual-regression,render-cv,update-citations}.yml`
- Modify: `_bibliography/papers.bib` (비움)

- [ ] **Step 1: 검사 추가** (`_site` 모드)

```python
pages = [(site / p).read_text() for p in ("index.html", "blog/index.html")]
for bad in ("example.com", "einstein", "medium.com", "blogspot", "your office"):
    assert all(bad not in h.lower() for h in pages)
assert not any((site / d / "index.html").exists() for d in ("cv", "publications", "news"))
```

- [ ] **Step 2: 설정 수정**
  - `_config.yml`: `title: blank`, `description`/`keywords`/`footer_text`를 본인 사이트용으로, `external_sources` 제거, `display_tags: []`, `display_categories: ["FastAPI", "Deep Learning", "github", "TOEIC"]`
  - `about.md`: `profile` 제거, `selected_papers: false`, `announcements.enabled: false`, `latest_posts.limit: 3`, 본문은 충북대 소프트웨어공학과 4학년 / Medical AI 관심 2~3문장
  - `socials.yml`: `github_username: SEOYUNJE`, `rss_icon: true`만
- [ ] **Step 3: 삭제 대상 제거**
- [ ] **Step 4: 커밋** — `feat: turn starter into research portfolio`

### Task 2b: Projects, 프로필, 연락처 (Task 2 다음)

Task 2의 값 중 아래와 충돌하는 것(`projects.md` 삭제, `profile` 제거, socials 목록)은 이 Task가 우선한다.

**Files:**

- Create: `_projects/{lung-image-analysis,deepguard,deepclip,endoscope-detection}.md`, `assets/img/prof_pic.jpg`(업로드 원본으로 교체)
- Keep/Modify: `_pages/projects.md`, `_pages/about.md`, `_data/socials.yml`, `_config.yml`, `test/check_site.py`

- [ ] **Step 1: 검사 추가** — `_site` 모드에서 `projects/index.html`에 네 프로젝트의 GitHub URL이 모두 있고, `index.html`에 `mailto:`가 없는지 확인
- [ ] **Step 2:** 프로젝트 카드 작성. front matter `layout: page`, `title`, `description`, `category`(`research`, Kaggle 항목은 `Kaggle`), `importance`, `redirect`(GitHub URL). 요약은 각 README 기준, DeepGuard는 팀 작품으로 표기
- [ ] **Step 3:** `profile.image: prof_pic.jpg`, `email: seoyunje2001@gmail.com`, `protect_email: true`
- [ ] **Step 4:** Kaggle 내용을 받았으면 `category: Kaggle` 카드 추가, 없으면 생략
- [ ] **Step 5: 커밋** — `feat: add projects, profile and contact`

### Task 3: 빌드 검증

- [ ] **Step 1:** `bundle install && bundle exec jekyll build` → 에러 없음
- [ ] **Step 2:** `python3 test/check_site.py _site` → exit 0
- [ ] **Step 3:** `jekyll serve` 후 About, Blog, k-means 글, `{{ }}` 글을 Playwright로 스크린샷, 눈으로 확인
- [ ] **Step 4:** 수정분 커밋 후 `git push`
