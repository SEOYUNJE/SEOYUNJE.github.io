"""Content checks: `check_site.py` (sources), `check_site.py _site` (build)."""

import re
import subprocess
import sys
from pathlib import Path

SLUGS = ["gc-vit", "efficientnet", "clip"]
REPOS = (
    "SEOYUNJE/ChestXray-Atlas",
    "Hanmoonsub/DeepGuard",
    "seoyunje/Deepclip",
    "SEOYUNJE/GI-Lesion-Detection",
)


def check_sources():
    posts = sorted(Path("_posts").glob("*.md"))
    slugs = [p.stem[11:] for p in posts]
    assert set(SLUGS) <= set(slugs), f"missing posts: {slugs}"
    for p in posts:
        text = p.read_text()
        assert not re.search(r"(?:\]\(|=[\"'])/develop_blog/", text), f"old path: {p}"
        assert "\\\\sin" not in text and "\\mathbf\\{" not in text, f"escaped math: {p}"
        assert not re.search(r"://\w+:(?!<)[^@/\s\"']+@", text), f"credential: {p}"
        assert len(re.findall(r"^\s*```", text, re.M)) % 2 == 0, f"open fence: {p}"
        for src in re.findall(r"(?:\]\(|src=[\"'])(/assets/[^)\"' ]+)", text):
            assert Path(src.lstrip("/")).is_file(), f"missing {src}: {p}"


def check_build(site):
    assert not (site / "test").exists(), "test/ published"
    cv = (site / "cv/index.html").read_text()
    assert "assets/pdf/cv.pdf" in cv, "no CV page"
    pdf = site / "assets/pdf/cv.pdf"
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    assert "Education" in text and "Awards" in text, "CV sections missing"
    flat = " ".join(text.split())
    assert all(k in flat for k in ("ChestXray Atlas", "GI Lesion Detection", "Vision-Language-Action", "Physical AI", "timm", "top 2.06%")), "CV out of date"
    assert "Explainable AI" not in flat, "stale research interest"
    assert "Materials Science" in text and "Mar. 2025 – Feb. 2027" in text, "CV education history"
    assert all(k in text for k in ("pip install deepclip", "pip install deepguard", "MCP", "Celeb-DF")), "CV open source"
    assert "Research Experience" in text and "BILab" in text, "CV research experience"
    assert all(d in text for d in ("Feb. 28, 2026", "Aug. 22, 2026", "Aug. 18, 2026")), "CV language dates"
    assert "BILab" in (site / "index.html").read_text(), "About research experience"
    assert not re.search(r"01\d[- ]?\d{3,4}[- ]?\d{4}|naver\.com|수험", text), "private data in CV"
    built = list(site.glob("blog/20*/*/index.html"))
    missing = set(SLUGS) - {p.parent.name for p in built}
    assert not missing, f"unbuilt posts: {sorted(missing)}"
    pages = {n: (site / n).read_text() for n in ("index.html", "blog/index.html", "projects/index.html")}
    for name, html in pages.items():
        for bad in ("example.com", "einstein", "medium.com", "blogspot", "blog.google", "your office"):
            assert bad not in html.lower(), f"placeholder {bad}: {name}"
    for repo in REPOS:
        assert f"github.com/{repo}".lower() in pages["projects/index.html"].lower(), f"no project: {repo}"
    assert "kaggle.com/seoyunje" in pages["projects/index.html"]
    assert (site / "assets/img/prof_pic.jpg").is_file()
    for name, html in {**pages, "cv/index.html": cv}.items():
        assert 'class="sp-hero' in html and "<canvas" in html, f"no space hero: {name}"
        assert "banner.svg" not in html and "pf-side" not in html, f"old layout: {name}"
    about = pages["index.html"]
    assert 'class="sp-porthole"' in about and "prof_pic.jpg" in about, "no porthole photo"
    route = re.search(r'<ol class="sp-route"[^>]*>(.*?)</ol>', about, re.S)
    assert route and route[1].count("<li") == 3, "flight path needs 3 waypoints"
    assert b"Exif" not in (site / "assets/img/prof_pic.jpg").read_bytes()[:4096], "photo keeps EXIF"
    assert not (site / "_hero.html").exists()
    for name, title in (("projects/index.html", "Projects"), ("blog/index.html", "Paper Study")):
        hero = pages[name].split('class="sp-hero-inner"')[1].split("</div>")[0]
        assert title in hero and "<p" not in hero, f"subtitle left: {name}"
    intro = about[about.index(">About me<") : about.index(">AI 프로젝트<")]
    assert all(k in intro for k in ("의료 AI 엔지니어", "의료 VLM", "VLA", "Physical AI", "수술 로봇", "의료 취약", "제공하고 싶습니다")) and "환원" not in intro and "설명 가능" not in intro and "<ul" not in intro, "goal-driven intro"
    assert "검사·수술 로봇" in intro and "흉부 X-ray" not in intro and "딥페이크" not in intro and "DeepGuard" not in intro, "medical-only intro"
    assert 'class="sp-intro"' in intro and len(" ".join(re.sub("<[^>]+>", "", intro).split())) < 460, "scannable intro"
    assert "서윤제입니다" not in intro, "first-person intro left"
    repos = re.findall(r'<li>\s*<b><a href="https://github.com/[^"]+"[^>]*>([^<]+)</a></b>', about)
    assert repos == ["GI-Lesion-Detection", "ChestXray-Atlas", "DeepGuard", "DeepClip"], f"repo rows: {repos}"
    table = re.search(r'<div class="pf-table"[^>]*>\s*<table>(.*?)</table>', about, re.S)
    assert table, "no awards table"
    assert re.findall(r"<th[^>]*>(.*?)</th>", table[1]) == ["Kaggle 대회", "주최", "내용", "결과"], "awards columns"
    assert table[1].count("<tr>") == 4 and "상위 2.06%" in table[1], "awards rows"
    assert "AI / ML Engineer, Contributing on Medical Domain" in about and "SEO YUN JE ·" not in about, "hero copy"
    assert "2027년 2월 졸업 예정" in about and "2025.03 – 2027.02" in about, "graduation date"
    assert "4학년" not in about and "21만" not in about, "stale About text"
    main = about[about.index('role="main"') : about.index("<footer")]
    heads = [h.strip() for h in re.findall(r"<h2[^>]*>(.*?)</h2>", main, re.S)]
    assert heads == ["About me", "AI 프로젝트", "수상", "기술 스택"], f"about sections: {heads}"
    stack = main[main.index("기술 스택") :]
    assert all(k in stack for k in ("<b>언어</b>", "Python", "PyTorch", "FastAPI", "Docker", "MCP")), "tech stack"
    assert not any(k in stack for k in ("컴퓨터 비전", "데이터·평가")), "removed rows"
    assert "Kaggle Notebooks에서는" not in main, "notebook line"
    assert "Paper Study" not in main, "Paper Study still on About"
    nav = re.findall(r'class="nav-link" href="([^"]+)"', about)
    assert nav == ["/", "/projects/", "/blog/", "/cv/"], f"nav order: {nav}"
    assert 'href="mailto:seoyunje2001@gmail.com"' in about, "no mail link"
    links = re.search(r'<ul class="sp-links">(.*?)</ul>', about, re.S)[1]
    for label in ("GitHub", "Kaggle", "Hugging Face", "seoyunje2001@gmail.com"):
        assert re.search(rf'<svg[^>]*aria-hidden="true"[^>]*>(?:(?!</a>).)*</svg>\s*{label}</a>', links, re.S), f"no logo: {label}"
    assert "Paper Study" in pages["blog/index.html"]
    projects = pages["projects/index.html"]
    assert projects.count("img.shields.io/github/stars/") == 4, "no star badges"
    assert len(re.findall(r'<div class="sp-title">\s*<h2>.*?</h2>\s*<img[^>]*shields', projects, re.S)) == 4, "stars not beside title"
    for text in re.findall(r'<span lang="en">(.*?)</span>', pages["index.html"]):
        assert f'<p lang="en">{text}</p>' in projects, f"description differs from repo About: {text}"
    tags = re.findall(r'<div class="sp-title">.*?<ul class="sp-tags"[^>]*>(.*?)</ul>\s*</div>', projects, re.S)
    assert [t.count("<li>") for t in tags] == [3, 3, 3, 3], "3 tags beside each title"
    assert "215,927" in projects and "huggingface.co/KoreaPeter" in projects, "no Hugging Face stats"
    assert projects.count("<table") == 4 and "pypi.org/project/deepclip" in projects and "pypi.org/project/deepguard" in projects and "## PyPI" not in projects and "## Kaggle" not in projects and "## Hugging" not in projects, "Kaggle markdown not rendered"
    assert len(re.findall(r'<div class="pf-table">\s*<table', projects)) == 4, "unwrapped table"
    assert "<h1" in cv, "no CV heading"
    gcvit = (site / "blog/2025/gc-vit/index.html").read_text()
    assert len(re.findall(r"<h1[ >]", gcvit)) == 1, "duplicate h1: gc-vit"
    assert all(" alt=" in img for img in re.findall(r"<img\b[^>]*>", gcvit)), "img without alt: gc-vit"
    post = "blog/2025/gc-vit/index.html"
    for name in ("index.html", "blog/index.html", "projects/index.html", "cv/index.html", post):
        html = (site / name).read_text()
        assert 'property="og:title"' in html, f"no OG tags: {name}"
        assert 'property="og:image" content="https://seoyunje.github.io/assets/img/og.png"' in html, f"no OG image: {name}"
        for img in re.findall(r"<img\b[^>]*>", html):
            if 'src="/assets/' in img:
                assert " width=" in img and " height=" in img, f"unsized image: {name}: {img}"
    assert (site / "assets/img/og.png").is_file(), "no og.png"
    local = [i for i in re.findall(r"<img\b[^>]*>", gcvit) if 'src="/assets/' in i]
    assert all("max-width: 100%" in i for i in local), "post image overflows on mobile"
    assert "vit_gif.gif" not in gcvit, "heavy GIF"
    video = re.search(r"<video\b[^>]*>", gcvit)
    assert video and "controls" in video[0] and "autoplay" not in video[0], "video controls"
    assert (site / "assets/video/vit.mp4").stat().st_size < 2_000_000, "video too big"
    assert len(re.findall(r'<img\b[^>]*loading="lazy"', gcvit)) >= 3, "no lazy images"
    assert all(" height=" in i for i in re.findall(r"<img\b[^>]*shields.io/github/stars[^>]*>", pages["projects/index.html"])), "unsized badge"
    for path in built:
        assert 'id="toc-sidebar"' in path.read_text(), f"no TOC: {path.parent.name}"
        assert re.search(r'<details class="pf-toc">.*?<a href="#', path.read_text(), re.S), f"no mobile TOC: {path.parent.name}"
    assert cv.count('class="pf-btn"') == 2, "unstyled CV buttons"
    for path in [site / "index.html", site / "blog/index.html", site / "cv/index.html", *built]:
        html = path.read_text()
        assert "/assets/a11y.css" in html and "/assets/a11y.js" in html, f"no a11y assets: {path}"
        assert "/assets/space.css" in html and "/assets/space.js" in html, f"no theme: {path}"
    for img in re.findall(r'<img\b[^>]*src="/assets/[^>]*>', gcvit):
        assert len(re.search(r'alt="([^"]*)"', img)[1]) > 20, f"vague alt: {img}"
    for d in ("publications", "news", "teaching", "books"):
        assert not (site / d / "index.html").exists(), f"leftover page: {d}"


def check_english(site):
    pairs = {"": "en/", "projects/": "en/projects/", "cv/": "en/cv/"}
    for ko, en in pairs.items():
        assert (site / en / "index.html").is_file(), f"no English page: /{en}"
        k, e = (site / ko / "index.html").read_text(), (site / en / "index.html").read_text()
        assert f'class="sp-lang" href="/{en}"' in k and f'class="sp-lang" href="/{ko}"' in e, f"no language switch: /{en}"
        body = e[e.index('role="main"') : e.index("<footer")]
        body = re.sub(r'<a class="sp-lang".*?</a>', "", body, flags=re.S)
        assert not re.search("[가-힣]", body), f"Korean left on /{en}"
        numbers = [re.findall(r"\d{1,3}(?:,\d{3})+", x[x.index('role="main"') : x.index("<footer")]) for x in (k, e)]
        assert numbers[0] == numbers[1], f"numbers differ: /{en}"


def check_orbit(site):
    css = (site / "assets/space.css").read_text()
    js = (site / "assets/space.js").read_text()
    assert "sp-space-default" in js, "dark is not the default"
    assert ".sp-repos" in js, "planets are not read from the project list"
    assert "#1d63ed" in css and "#2496ed" in css and "#06222b" not in css, "Docker blue palette lost"
    assert "#7ee0c3" not in css + js, "teal left over from the mock"
    for path in ("index.html", "en/index.html"):
        html = (site / path).read_text()
        assert 'class="sp-system"' in html, f"no orbit around the photo: {path}"
        assert "sp-planet" not in html, f"old planet horizon left: {path}"


if __name__ == "__main__":
    (check_build(Path(sys.argv[1])), check_english(Path(sys.argv[1])), check_orbit(Path(sys.argv[1]))) if len(sys.argv) > 1 else check_sources()
    print("ok")
