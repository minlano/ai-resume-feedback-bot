# 폰트 설치 가이드

## 🚀 빠른 설치 (권장)

### 1. 나눔고딕 다운로드
```bash
# Windows PowerShell에서 실행
Invoke-WebRequest -Uri "https://github.com/naver/nanumfont/releases/download/VER2.6/NanumFont_TTF_ALL.zip" -OutFile "NanumFont.zip"
Expand-Archive -Path "NanumFont.zip" -DestinationPath "temp_fonts"
Copy-Item "temp_fonts/NanumGothic.ttf" -Destination "assets/fonts/NanumGothic-Regular.ttf"
Remove-Item "NanumFont.zip", "temp_fonts" -Recurse -Force
```

### 2. 수동 다운로드
1. https://github.com/naver/nanumfont/releases 방문
2. `NanumFont_TTF_ALL.zip` 다운로드
3. 압축 해제 후 `NanumGothic.ttf` 파일을 찾기
4. 이 폴더에 `NanumGothic-Regular.ttf`로 이름 변경하여 복사

## 📁 필요한 파일
- `NanumGothic-Regular.ttf` (필수)
- `NanumGothic-Bold.ttf` (선택사항)

## ✅ 설치 확인
앱을 실행하고 PDF 생성 시 "✅ 한글 폰트 등록 성공: 프로젝트 폰트" 메시지가 나오면 성공!

## 📜 라이선스
나눔글꼴은 SIL Open Font License 1.1로 상업적 사용이 가능합니다.