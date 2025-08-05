"""
유틸 함수 모음
"""

import os
import streamlit as st
from datetime import datetime

def initialize_session_state():
    """세션 상태 초기화"""
    if 'api_key' not in st.session_state:
        st.session_state.api_key = ""
    
    if 'feedback_type' not in st.session_state:
        st.session_state.feedback_type = "종합 피드백"
        
    if 'detail_level' not in st.session_state:
        st.session_state.detail_level = 3
        
    if 'feedback' not in st.session_state:
        st.session_state.feedback = ""

def load_prompt_template():
    """프롬프트 템플릿 로드"""
    try:
        with open("prompts/feedback_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        # 기본 프롬프트 반환
        return """
당신은 자기소개서 전문 컨설턴트입니다. 
다음 기준으로 자기소개서를 분석하고 피드백을 제공해주세요:

피드백 유형: {feedback_type}
상세도: {detail_level}/5

분석 항목:
1. 구조와 논리성
2. 내용의 구체성과 차별성
3. 문법과 표현
4. 전반적인 완성도

개선 제안을 구체적으로 제시해주세요.
"""

def format_feedback(feedback_text):
    """피드백 텍스트 포맷팅"""
    if not feedback_text:
        return ""
        
    # 마크다운 형식으로 정리
    formatted = feedback_text.replace('\n\n', '\n\n---\n\n')
    return formatted

def get_file_info(filepath):
    """파일 정보 반환"""
    if not os.path.exists(filepath):
        return None
        
    stat = os.stat(filepath)
    return {
        'size': stat.st_size,
        'created': datetime.fromtimestamp(stat.st_ctime),
        'modified': datetime.fromtimestamp(stat.st_mtime)
    }

def validate_file_type(filename):
    """파일 타입 검증"""
    allowed_extensions = ['pdf', 'docx', 'txt']
    extension = filename.split('.')[-1].lower()
    return extension in allowed_extensions

def clean_text(text):
    """텍스트 정리"""
    if not text:
        return ""
        
    # 불필요한 공백 제거
    cleaned = ' '.join(text.split())
    
    # 특수 문자 정리
    cleaned = cleaned.replace('\x00', '')
    
    return cleaned

def create_download_link(file_path, link_text):
    """다운로드 링크 생성"""
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
        
        st.download_button(
            label=link_text,
            data=data,
            file_name=os.path.basename(file_path),
            mime="application/octet-stream"
        )

def log_activity(activity, details=""):
    """활동 로그 기록"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {activity}"
    
    if details:
        log_entry += f" - {details}"
        
    # 로그 파일에 기록 (실제 환경에서는 로깅 라이브러리 사용 권장)
    log_file = "data/activity.log"
    
    try:
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n")
    except:
        pass  # 로그 실패는 무시