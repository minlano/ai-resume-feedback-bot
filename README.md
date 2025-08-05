# 🤖 AI Resume Feedback Bot

<div align="center">

![AI Resume Feedback Bot](assets/LanoChat_Logo.png)

**AI 기반 자기소개서 피드백 시스템**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-green.svg)](https://openai.com/)
[![Google](https://img.shields.io/badge/Google-Gemini-orange.svg)](https://ai.google.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-FF4B4B.svg)](https://ai-resume-feedback.streamlit.app/)

*전문적인 AI 피드백으로 완벽한 자기소개서를 만들어보세요*

**🌐 [라이브 데모 체험하기](https://ai-resume-feedback.streamlit.app/) 🌐**

[🚀 빠른 시작](#-빠른-시작) • [📖 사용법](#-사용법) • [🛠️설치](#️-설치) • [🎯 기능](#-주요-기능) • [📝 예제](#-사용-예제)

</div>

---

## 📋 목차

- [🎯 프로젝트 소개](#-프로젝트-소개)
- [✨ 주요 기능](#-주요-기능)
- [🛠️ 설치](#️-설치)
- [🚀 빠른 시작](#-빠른-시작)
- [📖 사용법](#-사용법)
- [🎨 UI/UX 특징](#-uiux-특징)
- [🔧 기술 스택](#-기술-스택)
- [📁 프로젝트 구조](#-프로젝트-구조)
- [⚙️ 설정](#️-설정)
- [📝 사용 예제](#-사용-예제)
- [🤝 기여하기](#-기여하기)
- [📄 라이선스](#-라이선스)
- [🙏 감사의 말](#-감사의-말)

---

## 🎯 프로젝트 소개

**AI Resume Feedback Bot**은 **교육 목적으로 개발된** 혁신적인 자기소개서 분석 도구입니다. 최신 AI 기술을 활용하여 자기소개서의 구조, 내용, 표현을 종합적으로 분석하고 전문적인 피드백을 제공합니다.

### 🎓 교육적 가치

이 프로젝트는 다음과 같은 교육적 목적으로 개발되었습니다:

- **AI/ML 학습**: OpenAI GPT와 Google Gemini API 활용법 학습
- **웹 개발**: Streamlit을 이용한 인터랙티브 웹 애플리케이션 개발
- **문서 처리**: PDF, DOCX, TXT 파일 처리 기술 습득
- **UI/UX 디자인**: 사용자 친화적인 인터페이스 설계
- **프로젝트 관리**: 체계적인 소프트웨어 개발 프로세스 경험

### 🌟 특별한 점

- **🎯 맞춤형 분석**: 4가지 피드백 유형 × 5단계 상세도 = 20가지 분석 옵션
- **🤖 듀얼 AI**: OpenAI GPT와 Google Gemini 모델 지원으로 다각도 분석
- **📱 반응형 UI**: 모던하고 직관적인 사용자 인터페이스
- **⚡ 실시간 처리**: 빠른 파일 업로드와 즉시 피드백 생성
- **📊 시각적 피드백**: 통계와 차트를 통한 명확한 결과 제시

---

## ✨ 주요 기능

### 🔍 **지능형 분석 엔진**

| 기능 | 설명 | 지원 모델 |
|------|------|-----------|
| **종합 피드백** | 구조, 내용, 표현을 종합적으로 분석 | GPT-4, Gemini Pro |
| **구조 분석** | 논리적 흐름과 구성 체계 분석 | GPT-4, Gemini Pro |
| **내용 개선** | 구체성과 설득력 향상 제안 | GPT-4, Gemini Pro |
| **문법 검토** | 맞춤법, 문법, 표현 정확성 검토 | GPT-4, Gemini Pro |

### 📄 **다양한 파일 형식 지원**

```
✅ PDF 파일 (.pdf)     - 텍스트 기반 PDF 문서
✅ Word 문서 (.docx)   - Microsoft Word 파일
✅ 텍스트 파일 (.txt)  - 일반 텍스트 파일
```

### 🎨 **사용자 경험**

- **3단계 진행 표시**: 파일 업로드 → 피드백 생성 → 결과 다운로드
- **실시간 진행률**: 분석 과정을 실시간으로 확인
- **시각적 통계**: 피드백 길이, 읽기 시간, 사용 모델 정보
- **다운로드 옵션**: PDF 및 텍스트 파일로 결과 저장

### 🛡️ **안정성 & 보안**

- **포괄적 에러 처리**: 모든 예외 상황에 대한 사용자 친화적 메시지
- **API 키 보안**: 환경 변수를 통한 안전한 키 관리
- **파일 검증**: 업로드 파일의 형식과 크기 검증
- **세션 관리**: 효율적인 메모리 사용과 상태 관리

---

## 🛠️ 설치

### 📋 시스템 요구사항

- **Python**: 3.8 이상
- **운영체제**: Windows, macOS, Linux
- **메모리**: 최소 4GB RAM 권장
- **저장공간**: 500MB 이상

### 🔧 설치 과정

#### 1. 저장소 클론

```bash
git clone https://github.com/your-username/ai-resume-feedback-bot.git
cd ai-resume-feedback-bot
```

#### 2. 가상환경 생성 (권장)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

#### 4. 환경 변수 설정

`.env` 파일을 생성하고 API 키를 설정하세요:

```env
# OpenAI API 키 (선택사항)
OPENAI_API_KEY=your_openai_api_key_here

# Google Gemini API 키 (선택사항)
GEMINI_API_KEY=your_gemini_api_key_here
```

> 💡 **팁**: 최소 하나의 API 키는 설정해야 합니다.

---

## 🚀 빠른 시작

### 1️⃣ 애플리케이션 실행

```bash
streamlit run main.py
```

### 2️⃣ 브라우저에서 접속

```
http://localhost:8501
```

### 3️⃣ 첫 번째 분석

1. **API 설정 확인**: 사이드바에서 API 키 상태 확인
2. **모델 선택**: OpenAI GPT 또는 Google Gemini 선택
3. **파일 업로드**: 자기소개서 파일을 드래그 앤 드롭
4. **피드백 생성**: "🤖 AI 피드백 생성" 버튼 클릭
5. **결과 확인**: 생성된 피드백 검토 및 다운로드

---

## 📖 사용법

### 🎯 **피드백 유형 선택**

| 유형 | 적합한 상황 | 예상 소요 시간 |
|------|-------------|----------------|
| **종합 피드백** | 전체적인 검토가 필요할 때 | 2-3분 |
| **구조 분석** | 논리적 흐름 개선이 필요할 때 | 1-2분 |
| **내용 개선** | 구체성과 설득력 향상이 필요할 때 | 2-3분 |
| **문법 검토** | 최종 교정이 필요할 때 | 1-2분 |

### 📊 **상세도 설정 가이드**

```
레벨 1 🔸 핵심 포인트만 간단히        (초보자 추천)
레벨 2 🔸 주요 개선점 위주로          (일반 사용자)
레벨 3 🔸 균형잡힌 상세 분석          (기본 설정)
레벨 4 🔸 구체적이고 상세한 분석      (전문가 수준)
레벨 5 🔸 매우 상세하고 전문적인 분석  (완벽주의자)
```

### 🔄 **효과적인 사용 전략**

```mermaid
graph TD
    A[자기소개서 작성] --> B[1차: 종합 피드백 레벨 3]
    B --> C[구조 및 내용 수정]
    C --> D[2차: 구조 분석 레벨 4]
    D --> E[논리적 흐름 개선]
    E --> F[3차: 문법 검토 레벨 5]
    F --> G[최종 완성본]
```

---

## 🎨 UI/UX 특징

### 🌈 **모던 디자인**

- **그라데이션 헤더**: 시각적으로 매력적인 메인 헤더
- **카드형 레이아웃**: 정보를 구조화된 카드로 표시
- **반응형 디자인**: 다양한 화면 크기에 최적화
- **일관된 색상 체계**: 성공(녹색), 경고(노란색), 오류(빨간색)

### 🎯 **사용자 중심 설계**

- **3단계 진행 표시**: 현재 단계를 명확히 표시
- **실시간 피드백**: 모든 작업에 대한 즉시 응답
- **직관적 아이콘**: 의미를 쉽게 파악할 수 있는 이모지 사용
- **도움말 시스템**: 각 기능에 대한 상세한 설명 제공

### 📱 **반응형 인터페이스**

```css
/* 사이드바 너비 최적화 */
사이드바: 350px (넓은 화면에서 편안한 읽기)
메인 영역: 자동 조정 (콘텐츠에 따라 유연하게)
```

---

## 🔧 기술 스택

### 🐍 **Backend**

| 기술 | 버전 | 용도 |
|------|------|------|
| **Python** | 3.8+ | 메인 프로그래밍 언어 |
| **Streamlit** | 1.28+ | 웹 애플리케이션 프레임워크 |
| **OpenAI** | 1.3+ | GPT 모델 API 클라이언트 |
| **Google AI** | 0.3+ | Gemini 모델 API 클라이언트 |

### 📄 **문서 처리**

| 라이브러리 | 용도 |
|------------|------|
| **PyPDF2** | PDF 파일 텍스트 추출 |
| **python-docx** | Word 문서 처리 |
| **ReportLab** | PDF 생성 및 편집 |

### 🎨 **UI/UX**

| 기술 | 용도 |
|------|------|
| **CSS3** | 커스텀 스타일링 |
| **HTML5** | 구조화된 마크업 |
| **JavaScript** | 인터랙티브 요소 (Streamlit 내장) |

### 🛠️ **개발 도구**

```python
# 주요 의존성
streamlit>=1.28.0      # 웹 프레임워크
openai>=1.3.0          # OpenAI API
google-generativeai>=0.3.0  # Google Gemini API
PyPDF2>=3.0.0          # PDF 처리
python-docx>=0.8.11    # Word 문서 처리
reportlab>=4.0.0       # PDF 생성
python-dotenv>=1.0.0   # 환경 변수 관리
```

---

## 📁 프로젝트 구조

```
ai-resume-feedback-bot/
├── 📁 app/                     # 메인 애플리케이션
│   ├── 🐍 main.py             # 메인 애플리케이션 파일
│   ├── 🐍 sidebar.py          # 사이드바 구성 요소
│   ├── 🐍 feedback_generator.py # AI 피드백 생성 엔진
│   ├── 🐍 file_handler.py     # 파일 처리 및 PDF 생성
│   └── 🐍 utils.py            # 유틸리티 함수
├── 📁 assets/                  # 정적 자원
│   ├── 🖼️ LanoChat_Logo.png   # 애플리케이션 로고
│   └── 📁 fonts/              # 폰트 파일 (선택사항)
├── 📁 data/                    # 데이터 저장소
│   ├── 📁 uploads/            # 업로드된 파일
│   ├── 📁 outputs/            # 생성된 피드백 파일
│   └── 📁 backups/            # 백업 파일 (개발자 도구)
├── 📁 prompts/                 # AI 프롬프트 템플릿
│   └── 📄 feedback_prompt.txt # 피드백 생성 프롬프트
├── 📁 .streamlit/              # Streamlit 설정
│   └── ⚙️ config.toml         # 애플리케이션 설정
├── 🐍 main.py                 # 애플리케이션 진입점
├── 📋 requirements.txt        # Python 의존성
├── 🔐 .env                    # 환경 변수 (생성 필요)
├── 📖 README.md               # 프로젝트 문서
└── 📄 LICENSE                 # 라이선스 파일
```

### 📂 **주요 파일 설명**

| 파일 | 역할 | 중요도 |
|------|------|--------|
| `main.py` | 애플리케이션 진입점 및 메인 UI | ⭐⭐⭐ |
| `app/feedback_generator.py` | AI 피드백 생성 로직 | ⭐⭐⭐ |
| `app/file_handler.py` | 파일 업로드/다운로드 처리 | ⭐⭐⭐ |
| `app/sidebar.py` | 사이드바 UI 구성 | ⭐⭐ |
| `prompts/feedback_prompt.txt` | AI 프롬프트 템플릿 | ⭐⭐ |

---

## ⚙️ 설정

### 🔑 **API 키 설정**

#### OpenAI API 키 발급

1. [OpenAI 플랫폼](https://platform.openai.com/) 방문
2. 계정 생성 및 로그인
3. API Keys 섹션에서 새 키 생성
4. `.env` 파일에 `OPENAI_API_KEY` 설정

#### Google Gemini API 키 발급

1. [Google AI Studio](https://makersuite.google.com/) 방문
2. Google 계정으로 로그인
3. API 키 생성
4. `.env` 파일에 `GEMINI_API_KEY` 설정

### 🎛️ **Streamlit 설정**

`.streamlit/config.toml` 파일에서 애플리케이션 설정을 커스터마이징할 수 있습니다:

```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"

[server]
port = 8501
enableCORS = false
enableXsrfProtection = false
```

### 📝 **프롬프트 커스터마이징**

`prompts/feedback_prompt.txt` 파일을 수정하여 AI 피드백 스타일을 조정할 수 있습니다:

```text
당신은 전문적인 자기소개서 컨설턴트입니다.
다음 자기소개서를 분석하고 구체적이고 실용적인 피드백을 제공해주세요.

분석 유형: {feedback_type}
상세도: {detail_level}/5

[자기소개서 내용]
{content}

[피드백 요청사항]
- 구조적 개선점
- 내용의 구체성
- 표현의 적절성
- 전체적인 완성도
```

---

## 📝 사용 예제

### 🎯 **시나리오 1: 첫 번째 자기소개서 검토**

```python
# 1. 파일 업로드
uploaded_file = "my_resume.pdf"

# 2. 설정
feedback_type = "종합 피드백"
detail_level = 3
model = "OpenAI GPT"

# 3. 결과
"""
📋 종합 피드백 결과:

✅ 강점:
- 명확한 목표 의식과 열정이 잘 드러남
- 구체적인 경험 사례 제시

🔧 개선점:
- 도입부의 임팩트 강화 필요
- 성과 지표의 구체화 요구
- 마무리 부분의 미래 비전 보완

📊 통계:
- 분석 시간: 2분 30초
- 피드백 길이: 1,247자
- 예상 읽기 시간: 3분
"""
```

### 🎯 **시나리오 2: 구조 개선 집중 분석**

```python
# 설정
feedback_type = "구조 분석"
detail_level = 4
model = "Google Gemini"

# 결과
"""
🏗️ 구조 분석 결과:

📐 현재 구조:
1. 자기소개 (20%)
2. 경험 및 역량 (60%)
3. 포부 및 다짐 (20%)

💡 권장 구조:
1. 임팩트 있는 도입 (15%)
2. 핵심 경험 및 성과 (50%)
3. 역량 및 강점 (25%)
4. 미래 비전 및 기여 방안 (10%)

🔄 개선 방향:
- 단락 간 연결성 강화
- 논리적 흐름 개선
- 핵심 메시지 일관성 유지
"""
```

### 🎯 **시나리오 3: 최종 문법 검토**

```python
# 설정
feedback_type = "문법 검토"
detail_level = 5
model = "OpenAI GPT"

# 결과
"""
📝 문법 검토 결과:

✅ 맞춤법 검사: 98% 정확도
✅ 문법 검사: 95% 정확도
✅ 표현 적절성: 92% 적절

🔧 수정 제안:
1. 3번째 문단 2번째 줄: "경험을 쌓았습니다" → "경험을 축적했습니다"
2. 5번째 문단 1번째 줄: "능력을 기를 수 있었습니다" → "역량을 개발할 수 있었습니다"
3. 마지막 문단: "기여하겠습니다" → "기여하고자 합니다"

📊 문체 분석:
- 존댓말 일관성: 100%
- 문장 길이 적절성: 85%
- 전문 용어 사용: 적절
"""
```

---

## 🤝 기여하기

### 🌟 **기여 방법**

1. **Fork** 이 저장소를 포크합니다
2. **Branch** 새로운 기능 브랜치를 생성합니다
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit** 변경사항을 커밋합니다
   ```bash
   git commit -m 'Add some amazing feature'
   ```
4. **Push** 브랜치에 푸시합니다
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Pull Request** 풀 리퀘스트를 생성합니다

### 🐛 **버그 리포트**

버그를 발견하셨나요? [Issues](https://github.com/your-username/ai-resume-feedback-bot/issues)에서 다음 정보와 함께 리포트해주세요:

- **환경 정보**: OS, Python 버전, 브라우저
- **재현 단계**: 버그를 재현하는 구체적인 단계
- **예상 결과**: 어떤 결과를 예상했는지
- **실제 결과**: 실제로 어떤 일이 발생했는지
- **스크린샷**: 가능하다면 스크린샷 첨부

### 💡 **기능 제안**

새로운 기능을 제안하고 싶으시다면:

1. [Issues](https://github.com/your-username/ai-resume-feedback-bot/issues)에서 `enhancement` 라벨로 이슈 생성
2. 기능의 목적과 사용 사례 설명
3. 가능하다면 구현 방법 제안
4. 커뮤니티 피드백 수집

### 📋 **개발 가이드라인**

- **코드 스타일**: PEP 8 준수
- **문서화**: 모든 함수에 docstring 작성
- **테스트**: 새로운 기능에 대한 테스트 코드 작성
- **커밋 메시지**: 명확하고 설명적인 커밋 메시지

---

## 📄 라이선스

이 프로젝트는 **MIT 라이선스** 하에 배포됩니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

```
MIT License

Copyright (c) 2024 AI Resume Feedback Bot

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🙏 감사의 말

### 🎓 **교육적 목적**

이 프로젝트는 **교육 목적으로 개발되었으며**, 다음과 같은 학습 목표를 달성하기 위해 만들어졌습니다:

- **AI/ML 기술 학습**: 최신 AI 모델 API 활용법
- **웹 개발 실습**: Streamlit을 이용한 실용적인 웹 애플리케이션 개발
- **소프트웨어 엔지니어링**: 체계적인 프로젝트 구조와 개발 프로세스
- **사용자 경험 설계**: 직관적이고 효과적인 UI/UX 구현

### 🌟 **영감과 참고**

- **OpenAI**: GPT 모델의 강력한 자연어 처리 능력
- **Google**: Gemini 모델의 혁신적인 AI 기술
- **Streamlit**: 빠르고 아름다운 웹 앱 개발 프레임워크
- **Python 커뮤니티**: 풍부한 라이브러리와 도구들

### 🤝 **커뮤니티**

이 프로젝트는 오픈소스 커뮤니티의 지원과 기여로 발전하고 있습니다. 모든 기여자들에게 감사드립니다.

### 📞 **연락처**

- **프로젝트 관리자**: [GitHub Profile](https://github.com/your-username)
- **이슈 및 제안**: [GitHub Issues](https://github.com/your-username/ai-resume-feedback-bot/issues)
- **토론 및 질문**: [GitHub Discussions](https://github.com/your-username/ai-resume-feedback-bot/discussions)

---

<div align="center">

### 🚀 **지금 시작해보세요!**

```bash
git clone https://github.com/your-username/ai-resume-feedback-bot.git
cd ai-resume-feedback-bot
pip install -r requirements.txt
streamlit run main.py
```

**완벽한 자기소개서를 위한 AI 파트너가 되어드리겠습니다!**

---

⭐ **이 프로젝트가 도움이 되셨다면 Star를 눌러주세요!** ⭐

[![GitHub stars](https://img.shields.io/github/stars/your-username/ai-resume-feedback-bot.svg?style=social&label=Star)](https://github.com/your-username/ai-resume-feedback-bot)
[![GitHub forks](https://img.shields.io/github/forks/your-username/ai-resume-feedback-bot.svg?style=social&label=Fork)](https://github.com/your-username/ai-resume-feedback-bot/fork)

</div>