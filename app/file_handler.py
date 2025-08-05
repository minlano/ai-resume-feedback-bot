"""
PDF 업로드/다운로드/변환 관련 로직
"""

import os
import io
import streamlit as st
from datetime import datetime
import PyPDF2
import docx
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import platform

def handle_file_upload(uploaded_file):
    """업로드된 파일 처리 및 저장"""
    try:
        # uploads 폴더가 없으면 생성
        upload_dir = "data/uploads"
        os.makedirs(upload_dir, exist_ok=True)
        
        # 원본 파일명을 세션에 저장
        st.session_state.uploaded_filename = uploaded_file.name
        
        # 파일 저장
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{uploaded_file.name}"
        upload_path = os.path.join(upload_dir, filename)
        
        with open(upload_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        st.success(f"파일이 저장되었습니다: {filename}")
        
        # 파일 내용 추출
        content = extract_text_from_file(uploaded_file)
        
        if content:
            st.success("텍스트 추출이 완료되었습니다!")
            return content, upload_path
        else:
            return None, upload_path
        
    except Exception as e:
        st.error(f"파일 처리 중 오류가 발생했습니다: {str(e)}")
        return None, None

def extract_text_from_file(uploaded_file):
    """파일에서 텍스트 추출"""
    file_extension = uploaded_file.name.split('.')[-1].lower()
    
    try:
        # 파일 포인터를 처음으로 되돌림
        uploaded_file.seek(0)
        
        if file_extension == 'pdf':
            return extract_text_from_pdf(uploaded_file)
        elif file_extension == 'docx':
            return extract_text_from_docx(uploaded_file)
        elif file_extension == 'txt':
            return uploaded_file.read().decode('utf-8')
        else:
            st.error("지원하지 않는 파일 형식입니다. (PDF, DOCX, TXT만 지원)")
            return None
            
    except Exception as e:
        st.error(f"텍스트 추출 중 오류: {str(e)}")
        return None

def extract_text_from_pdf(pdf_file):
    """PDF에서 텍스트 추출"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        st.info(f"PDF 페이지 수: {len(pdf_reader.pages)}")
        
        for i, page in enumerate(pdf_reader.pages):
            page_text = page.extract_text()
            text += f"\n--- 페이지 {i+1} ---\n"
            text += page_text + "\n"
        
        if not text.strip():
            st.warning("PDF에서 텍스트를 추출할 수 없습니다. 이미지 기반 PDF이거나 보호된 파일일 수 있습니다.")
            return None
            
        return text.strip()
        
    except Exception as e:
        st.error(f"PDF 텍스트 추출 오류: {str(e)}")
        return None

def extract_text_from_docx(docx_file):
    """DOCX에서 텍스트 추출"""
    try:
        doc = docx.Document(docx_file)
        text = ""
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text + "\n"
        
        if not text.strip():
            st.warning("DOCX 파일에서 텍스트를 찾을 수 없습니다.")
            return None
            
        return text.strip()
        
    except Exception as e:
        st.error(f"DOCX 텍스트 추출 오류: {str(e)}")
        return None

def validate_file_type(filename):
    """파일 타입 검증"""
    allowed_extensions = ['pdf', 'docx', 'txt']
    extension = filename.split('.')[-1].lower()
    return extension in allowed_extensions

def get_file_info(uploaded_file):
    """업로드된 파일 정보 반환"""
    return {
        'name': uploaded_file.name,
        'size': uploaded_file.size,
        'type': uploaded_file.type,
        'extension': uploaded_file.name.split('.')[-1].lower()
    }

def clean_extracted_text(text):
    """추출된 텍스트 정리"""
    if not text:
        return ""
    
    # 불필요한 공백 및 줄바꿈 정리
    lines = text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        line = line.strip()
        if line and not line.startswith('---'):  # 페이지 구분자 제외
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def find_korean_font():
    """프로젝트 내부 및 시스템에서 사용 가능한 한글 폰트 찾기"""
    # 1순위: 프로젝트 내부 폰트 (배포 환경에서 확실함)
    project_fonts = [
        "assets/fonts/NanumGothic-Regular.ttf",
        "assets/fonts/NanumGothic.ttf",
        "assets/fonts/NotoSansKR-Regular.ttf",
        "assets/fonts/malgun.ttf",
    ]
    
    for font_path in project_fonts:
        if os.path.exists(font_path):
            return font_path, "프로젝트 폰트"
    
    # 2순위: 시스템 폰트 (로컬 개발 환경)
    system = platform.system()
    system_fonts = []
    
    if system == "Windows":
        system_fonts = [
            "C:/Windows/Fonts/malgun.ttf",      # 맑은 고딕
            "C:/Windows/Fonts/gulim.ttc",       # 굴림
            "C:/Windows/Fonts/batang.ttc",      # 바탕
            "C:/Windows/Fonts/NanumGothic.ttf", # 나눔고딕
        ]
    elif system == "Darwin":  # macOS
        system_fonts = [
            "/System/Library/Fonts/AppleSDGothicNeo.ttc",
            "/Library/Fonts/NanumGothic.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    else:  # Linux
        system_fonts = [
            "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/TTF/NanumGothic.ttf",
        ]
    
    for font_path in system_fonts:
        if os.path.exists(font_path):
            return font_path, "시스템 폰트"
    
    return None, None

def register_korean_font():
    """한글 폰트 등록"""
    try:
        font_path, font_source = find_korean_font()
        
        if font_path:
            pdfmetrics.registerFont(TTFont('KoreanFont', font_path))
            st.success(f"✅ 한글 폰트 등록 성공: {font_source}")
            return 'KoreanFont'
        else:
            # 폰트가 없는 경우 안내 메시지
            st.error("❌ 한글 폰트를 찾을 수 없습니다!")
            st.markdown("""
            **해결 방법:**
            1. `assets/fonts/` 폴더에 `NanumGothic-Regular.ttf` 파일을 추가하세요
            2. 나눔고딕 다운로드: https://hangeul.naver.com/font
            3. 또는 Google Fonts에서 Noto Sans KR 다운로드
            
            **현재 상태:** 기본 폰트 사용 (한글이 깨질 수 있음)
            """)
            return 'Helvetica'
            
    except Exception as e:
        st.error(f"❌ 폰트 등록 중 오류: {str(e)}")
        st.info("기본 폰트를 사용합니다. 한글이 제대로 표시되지 않을 수 있습니다.")
        return 'Helvetica'

def create_feedback_pdf(feedback_content, improvement_example=None, full_improved_resume=None, original_filename=None, model_used=None, feedback_type=None, detail_level=None):
    """피드백 결과를 PDF로 생성"""
    buffer = io.BytesIO()
    
    try:
        # outputs 폴더가 없으면 생성
        output_dir = "data/outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        # 한글 폰트 등록
        korean_font = register_korean_font()
        
        # PDF 문서 생성
        doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=1*inch, bottomMargin=1*inch)
        styles = getSampleStyleSheet()
        
        # 스타일 정의 (한글 폰트 적용)
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontName=korean_font,
            fontSize=18,
            spaceAfter=30,
            alignment=1,  # 중앙 정렬
            textColor='#2E86AB'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontName=korean_font,
            fontSize=14,
            spaceAfter=12,
            spaceBefore=20,
            textColor='#A23B72'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontName=korean_font,
            fontSize=10,
            leading=14,
            spaceAfter=6
        )
        
        info_style = ParagraphStyle(
            'InfoStyle',
            parent=styles['Normal'],
            fontName=korean_font,
            fontSize=9,
            textColor='#666666',
            spaceAfter=6
        )
        
        # 내용 구성
        story = []
        
        # 제목
        story.append(Paragraph("📝 자기소개서 AI 피드백 결과", title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # 메타 정보
        timestamp = datetime.now().strftime("%Y년 %m월 %d일 %H시 %M분")
        story.append(Paragraph(f"생성 일시: {timestamp}", info_style))
        
        if original_filename:
            story.append(Paragraph(f"원본 파일: {original_filename}", info_style))
        
        if model_used:
            story.append(Paragraph(f"사용 모델: {model_used}", info_style))
        
        if feedback_type:
            story.append(Paragraph(f"피드백 유형: {feedback_type}", info_style))
        
        if detail_level:
            story.append(Paragraph(f"상세도: {detail_level}/5", info_style))
        
        story.append(Spacer(1, 0.4*inch))
        
        # 피드백 내용
        story.append(Paragraph("📊 AI 분석 결과", heading_style))
        
        # 마크다운 스타일 텍스트를 HTML로 변환하여 처리
        feedback_lines = feedback_content.split('\n')
        for line in feedback_lines:
            line = line.strip()
            if line:
                # 마크다운 헤더 처리
                if line.startswith('####'):
                    header_text = line.replace('####', '').strip()
                    story.append(Paragraph(header_text, heading_style))
                elif line.startswith('###'):
                    header_text = line.replace('###', '').strip()
                    story.append(Paragraph(header_text, heading_style))
                elif line.startswith('**') and line.endswith('**'):
                    bold_text = line.replace('**', '').strip()
                    story.append(Paragraph(f"<b>{bold_text}</b>", normal_style))
                elif line.startswith('- '):
                    bullet_text = line.replace('- ', '• ').strip()
                    story.append(Paragraph(bullet_text, normal_style))
                else:
                    story.append(Paragraph(line, normal_style))
        
        # 개선 예시가 있는 경우 추가
        if improvement_example:
            story.append(Spacer(1, 0.3*inch))
            story.append(Paragraph("🔧 개선 예시", heading_style))
            
            improvement_lines = improvement_example.split('\n')
            for line in improvement_lines:
                line = line.strip()
                if line:
                    if line.startswith('###'):
                        header_text = line.replace('###', '').strip()
                        story.append(Paragraph(header_text, heading_style))
                    elif line.startswith('**') and line.endswith('**'):
                        bold_text = line.replace('**', '').strip()
                        story.append(Paragraph(f"<b>{bold_text}</b>", normal_style))
                    elif line.startswith('- '):
                        bullet_text = line.replace('- ', '• ').strip()
                        story.append(Paragraph(bullet_text, normal_style))
                    else:
                        story.append(Paragraph(line, normal_style))
        
        # 전체 개선안이 있는 경우 추가
        if full_improved_resume:
            story.append(Spacer(1, 0.3*inch))
            story.append(Paragraph("🔄 전체 자기소개서 개선안", heading_style))
            
            full_improved_lines = full_improved_resume.split('\n')
            for line in full_improved_lines:
                line = line.strip()
                if line:
                    if line.startswith('###'):
                        header_text = line.replace('###', '').strip()
                        story.append(Paragraph(header_text, heading_style))
                    elif line.startswith('**') and line.endswith('**'):
                        bold_text = line.replace('**', '').strip()
                        story.append(Paragraph(f"<b>{bold_text}</b>", normal_style))
                    elif line.startswith('- '):
                        bullet_text = line.replace('- ', '• ').strip()
                        story.append(Paragraph(bullet_text, normal_style))
                    else:
                        story.append(Paragraph(line, normal_style))
        
        # 푸터 정보
        story.append(Spacer(1, 0.5*inch))
        story.append(Paragraph("─" * 50, info_style))
        story.append(Paragraph("AI Resume Feedback Bot으로 생성된 결과입니다.", info_style))
        
        # PDF 생성
        doc.build(story)
        
        # 파일 저장
        timestamp_file = datetime.now().strftime("%Y%m%d_%H%M%S")
        model_name = model_used.replace(" ", "_") if model_used else "AI"
        pdf_filename = f"resume_feedback_{model_name}_{timestamp_file}.pdf"
        output_path = os.path.join(output_dir, pdf_filename)
        
        with open(output_path, "wb") as f:
            f.write(buffer.getvalue())
        
        st.success(f"📁 PDF 파일이 저장되었습니다: {pdf_filename}")
        
        buffer.seek(0)
        return buffer.getvalue(), pdf_filename, output_path
        
    except Exception as e:
        st.error(f"PDF 생성 중 오류: {str(e)}")
        return None, None, None

def save_text_result(content, filename_prefix="result", file_extension="txt"):
    """텍스트 결과를 파일로 저장"""
    try:
        # outputs 폴더가 없으면 생성
        output_dir = "data/outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        # 파일명 생성
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{filename_prefix}_{timestamp}.{file_extension}"
        output_path = os.path.join(output_dir, filename)
        
        # 파일 저장
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        st.success(f"📁 파일이 저장되었습니다: {filename}")
        return output_path, filename
        
    except Exception as e:
        st.error(f"파일 저장 중 오류: {str(e)}")
        return None, None

def get_saved_files_list():
    """저장된 파일 목록 반환"""
    try:
        output_dir = "data/outputs"
        if not os.path.exists(output_dir):
            return []
        
        files = []
        for filename in os.listdir(output_dir):
            filepath = os.path.join(output_dir, filename)
            if os.path.isfile(filepath):
                stat = os.stat(filepath)
                files.append({
                    'name': filename,
                    'path': filepath,
                    'size': stat.st_size,
                    'created': datetime.fromtimestamp(stat.st_ctime),
                    'modified': datetime.fromtimestamp(stat.st_mtime)
                })
        
        # 수정 시간 기준으로 정렬 (최신순)
        files.sort(key=lambda x: x['modified'], reverse=True)
        return files
        
    except Exception as e:
        st.error(f"파일 목록 조회 중 오류: {str(e)}")
        return []

def save_feedback_as_pdf(feedback_content):
    """기존 호환성을 위한 간단한 PDF 생성 함수"""
    try:
        buffer = io.BytesIO()
        
        # 한글 폰트 등록
        korean_font = register_korean_font()
        
        # PDF 문서 생성
        doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=1*inch, bottomMargin=1*inch)
        styles = getSampleStyleSheet()
        
        # 스타일 정의
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Title'],
            fontName=korean_font,
            fontSize=16,
            spaceAfter=20,
            alignment=1
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontName=korean_font,
            fontSize=10,
            leading=14,
            spaceAfter=6
        )
        
        # 내용 구성
        story = []
        story.append(Paragraph("AI 피드백 결과", title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # 피드백 내용 추가
        feedback_lines = feedback_content.split('\n')
        for line in feedback_lines:
            line = line.strip()
            if line:
                story.append(Paragraph(line, normal_style))
        
        # PDF 생성
        doc.build(story)
        buffer.seek(0)
        
        return buffer
        
    except Exception as e:
        st.error(f"PDF 생성 실패: {str(e)}")
        return None

def cleanup_old_files(days=30):
    """오래된 파일 정리"""
    try:
        output_dir = "data/outputs"
        if not os.path.exists(output_dir):
            return 0
        
        current_time = datetime.now().timestamp()
        cutoff_time = current_time - (days * 24 * 60 * 60)
        
        cleaned_count = 0
        for filename in os.listdir(output_dir):
            filepath = os.path.join(output_dir, filename)
            if os.path.isfile(filepath):
                if os.path.getctime(filepath) < cutoff_time:
                    os.remove(filepath)
                    cleaned_count += 1
        
        return cleaned_count
        
    except Exception as e:
        st.error(f"파일 정리 중 오류: {str(e)}")
        return 0