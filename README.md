# 서윤제 · 연구 포트폴리오

Medical AI 연구자를 지망하는 서윤제의 포트폴리오 사이트 소스입니다.

**https://seoyunje.github.io**

| 페이지                                           | 내용                                 |
| ------------------------------------------------ | ------------------------------------ |
| [About](https://seoyunje.github.io/)             | 소개, 연구 경험, 최근 논문 노트      |
| [Paper Study](https://seoyunje.github.io/blog/)  | 읽고 정리한 논문                     |
| [Projects](https://seoyunje.github.io/projects/) | 프로젝트, PyPI, Hugging Face, Kaggle |
| [CV](https://seoyunje.github.io/cv/)             | 이력서 (PDF)                         |

## 로컬 실행

Ruby 3.3과 ImageMagick이 필요합니다.

```bash
bundle install
bundle exec jekyll serve   # http://localhost:4000
```

## 내용 수정

| 바꿀 것                       | 파일                                        |
| ----------------------------- | ------------------------------------------- |
| 소개, 사이드바                | `_pages/about.md`, `_pages/_sidebar.liquid` |
| 논문 노트                     | `_posts/YYYY-MM-DD-제목.md`                 |
| 프로젝트 카드                 | `_projects/*.md`                            |
| PyPI, Hugging Face, Kaggle 표 | `_pages/projects.md`                        |

CV는 `bin/build_cv.py`를 고치고 재생성합니다. Python 3와 Chromium이 필요하며, 경로가 다르면 `CHROME`으로 지정합니다.

```bash
python3 bin/build_cv.py
```

## 검사와 배포

```bash
bundle exec jekyll build
python3 test/check_site.py         # 원본 검사
python3 test/check_site.py _site   # 빌드 검사 (poppler-utils 필요)
```

`main`에 반영하면 GitHub Actions가 빌드해서 `gh-pages` 브랜치로 배포합니다.

## 라이선스

[al-folio](https://github.com/alshedivat/al-folio) 템플릿을 기반으로 하며, 템플릿 코드는 [MIT License](LICENSE)를 따릅니다.
