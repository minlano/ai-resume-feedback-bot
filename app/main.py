"""
AI Resume Feedback Bot - Main Application
Streamlit 기반 자기소개서 피드백 생성 애플리케이션
"""

import streamlit as st
from sidebar import setup_sidebar
from feedback_generator import generate_feedback
from file_handler import handle_file_upload, save_feedback_as_pdf
from utils import initialize_session_state
from datetime import datetime

def main():
    """메인 애플리케이션 실행"""
    st.set_page_config(
        page_title="AI Resume Feedback Bot",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # 커스텀 CSS 스타일 적용
    st.markdown("""
    <style>
    /* 사이드바 너비 조정 */
    .css-1d391kg {
        width: 350px;
    }
    
    .css-1lcbmhc {
        width: 350px;
    }
    
    .css-17eq0hr {
        width: 350px;
    }
    
    /* 메인 컨텐츠 영역 조정 */
    .main .block-container {
        padding-left: 370px;
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .upload-section {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #dee2e6;
        margin: 1rem 0;
    }
    
    .feedback-section {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    
    .info-message {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
    
    .stButton > button {
        width: 100%;
        border-radius: 20px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .metric-container {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    
    /* 사이드바 내 표 스타일 개선 */
    .sidebar-table {
        width: 100%;
        border-collapse: collapse;
        margin: 1rem 0;
        font-size: 0.85rem;
    }
    
    .sidebar-table th,
    .sidebar-table td {
        border: 1px solid #ddd;
        padding: 8px;
        text-align: left;
    }
    
    .sidebar-table th {
        background-color: #f2f2f2;
        font-weight: bold;
    }
    
    .sidebar-table tr:nth-child(even) {
        background-color: #f9f9f9;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # 세션 상태 초기화
    initialize_session_state()
    
    # 사이드바 설정
    setup_sidebar()
    
    # 메인 헤더
    st.markdown("""
    <div class="main-header">
        <h1>🤖 AI Resume Feedback Bot</h1>
        <p>자기소개서를 업로드하고 전문적인 AI 피드백을 받아보세요!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 파일 업로드 섹션
    st.markdown("""
    <div class="upload-section">
        <h3>📁 파일 업로드</h3>
        <p>지원하는 파일 형식: PDF, DOCX, TXT</p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "자기소개서 파일을 선택하세요",
        type=['pdf', 'docx', 'txt'],
        help="PDF, Word 문서(.docx), 텍스트 파일(.txt)을 업로드할 수 있습니다."
    )
    
    # 진행 단계 표시
    progress_col1, progress_col2, progress_col3 = st.columns(3)
    
    with progress_col1:
        if uploaded_file:
            st.markdown("✅ **1단계: 파일 업로드 완료**")
        else:
            st.markdown("📁 **1단계: 파일 업로드**")
    
    with progress_col2:
        if hasattr(st.session_state, 'feedback') and st.session_state.feedback:
            st.markdown("✅ **2단계: 피드백 생성 완료**")
        else:
            st.markdown("🤖 **2단계: 피드백 생성**")
    
    with progress_col3:
        if hasattr(st.session_state, 'feedback') and st.session_state.feedback:
            st.markdown("📥 **3단계: 결과 다운로드**")
        else:
            st.markdown("⏳ **3단계: 결과 다운로드**")
    
    st.markdown("---")
    
    if uploaded_file:
        # 파일 정보 표시
        file_details = {
            "파일명": uploaded_file.name,
            "파일 크기": f"{uploaded_file.size / 1024:.1f} KB",
            "파일 형식": uploaded_file.type
        }
        
        with st.expander("📄 업로드된 파일 정보", expanded=True):
            for key, value in file_details.items():
                st.write(f"**{key}**: {value}")
        
        # 파일 처리 및 피드백 생성
        try:
            with st.spinner("📖 파일 내용을 분석하고 있습니다..."):
                content = handle_file_upload(uploaded_file)
            
            if content:
                # 텍스트 미리보기
                with st.expander("📝 추출된 텍스트 미리보기", expanded=False):
                    preview_text = content[:500] + "..." if len(content) > 500 else content
                    st.text_area("내용 미리보기", preview_text, height=150, disabled=True)
                    st.info(f"총 {len(content):,} 문자가 추출되었습니다.")
                
                st.markdown("""
                <div class="success-message">
                    ✅ 파일이 성공적으로 업로드되고 텍스트가 추출되었습니다!
                </div>
                """, unsafe_allow_html=True)
                
                # 피드백 생성 버튼
                if st.button("🤖 AI 피드백 생성", type="primary", help="AI가 자기소개서를 분석하여 전문적인 피드백을 제공합니다"):
                    try:
                        # 진행 상황 표시
                        progress_bar = st.progress(0)
                        status_text = st.empty()
                        
                        status_text.text("🔍 AI 모델 준비 중...")
                        progress_bar.progress(20)
                        
                        status_text.text("📖 자기소개서 내용 분석 중...")
                        progress_bar.progress(40)
                        
                        status_text.text("🤖 AI 피드백 생성 중...")
                        progress_bar.progress(60)
                        
                        feedback = generate_feedback(content)
                        
                        status_text.text("✅ 피드백 생성 완료!")
                        progress_bar.progress(100)
                        
                        st.session_state.feedback = feedback
                        st.session_state.feedback_generated_time = datetime.now()
                        
                        # 진행 상황 표시 제거
                        progress_bar.empty()
                        status_text.empty()
                        
                        st.rerun()  # 페이지 새로고침으로 피드백 표시
                        
                    except Exception as e:
                        st.markdown(f"""
                        <div class="error-message">
                            ❌ 피드백 생성 중 오류가 발생했습니다: {str(e)}
                        </div>
                        """, unsafe_allow_html=True)
                        st.error("다시 시도해주세요. 문제가 지속되면 API 설정을 확인해주세요.")
            else:
                st.markdown("""
                <div class="error-message">
                    ❌ 파일에서 텍스트를 추출할 수 없습니다.
                </div>
                """, unsafe_allow_html=True)
                st.error("다른 파일을 시도해보거나, 텍스트가 포함된 파일인지 확인해주세요.")
                
        except Exception as e:
            st.markdown(f"""
            <div class="error-message">
                ❌ 파일 처리 중 오류가 발생했습니다: {str(e)}
            </div>
            """, unsafe_allow_html=True)
            st.error("지원되는 파일 형식(PDF, DOCX, TXT)인지 확인해주세요.")
    
    # 피드백이 세션에 있으면 항상 표시
    if hasattr(st.session_state, 'feedback') and st.session_state.feedback:
        st.markdown("---")
        
        # 피드백 섹션 헤더
        st.markdown("""
        <div class="feedback-section">
            <h2>📋 AI 피드백 결과</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # 피드백 생성 시간 표시
        if hasattr(st.session_state, 'feedback_generated_time'):
            generation_time = st.session_state.feedback_generated_time
            st.markdown(f"""
            <div class="info-message">
                🕒 생성 시간: {generation_time.strftime('%Y년 %m월 %d일 %H시 %M분')}
            </div>
            """, unsafe_allow_html=True)
        
        # 피드백 내용을 스타일링된 박스에 표시
        st.markdown("""
        <div style="
            background-color: #ffffff;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            border-left: 4px solid #667eea;
            margin: 1rem 0;
        ">
        """, unsafe_allow_html=True)
        
        st.markdown(st.session_state.feedback)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # 성공 메시지
        st.markdown("""
        <div class="success-message">
            ✅ AI 피드백이 성공적으로 생성되었습니다!
        </div>
        """, unsafe_allow_html=True)
        
        # 통계 정보 표시
        feedback_stats = {
            "피드백 길이": f"{len(st.session_state.feedback):,} 문자",
            "예상 읽기 시간": f"{len(st.session_state.feedback) // 200 + 1} 분",
            "생성 모델": st.session_state.get('model_choice', 'AI 모델')
        }
        
        stats_col1, stats_col2, stats_col3 = st.columns(3)
        
        with stats_col1:
            st.metric("📊 피드백 길이", f"{len(st.session_state.feedback):,} 문자")
        
        with stats_col2:
            reading_time = len(st.session_state.feedback) // 200 + 1
            st.metric("⏱️ 예상 읽기 시간", f"{reading_time} 분")
        
        with stats_col3:
            model_name = st.session_state.get('model_choice', 'AI 모델')
            st.metric("🤖 사용 모델", model_name)
        
        st.markdown("---")
        
        # 다운로드 섹션
        st.markdown("### 📥 결과 다운로드")
        
        col1, col2 = st.columns(2)
        
        with col1:
            try:
                # PDF 다운로드 버튼
                pdf_buffer = save_feedback_as_pdf(st.session_state.feedback)
                if pdf_buffer:
                    st.download_button(
                        label="📄 PDF로 다운로드",
                        data=pdf_buffer,
                        file_name=f"AI_피드백_결과_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                        mime="application/pdf",
                        help="피드백 결과를 PDF 파일로 다운로드합니다"
                    )
                else:
                    st.error("PDF 생성에 실패했습니다.")
            except Exception as e:
                st.error(f"PDF 생성 중 오류가 발생했습니다: {str(e)}")
        
        with col2:
            # 텍스트 파일 다운로드 버튼
            text_content = f"""AI 자기소개서 피드백 결과

생성 시간: {datetime.now().strftime('%Y년 %m월 %d일 %H시 %M분')}
사용 모델: {st.session_state.get('model_choice', 'AI 모델')}

{'='*50}

{st.session_state.feedback}

{'='*50}

AI Resume Feedback Bot으로 생성된 결과입니다.
"""
            st.download_button(
                label="📝 텍스트로 다운로드",
                data=text_content.encode('utf-8'),
                file_name=f"AI_피드백_결과_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                help="피드백 결과를 텍스트 파일로 다운로드합니다"
            )
        
        # 새로운 분석 버튼
        st.markdown("---")
        if st.button("🔄 새로운 파일 분석하기", help="다른 자기소개서를 분석하려면 클릭하세요"):
            # 세션 상태 초기화
            if 'feedback' in st.session_state:
                del st.session_state.feedback
            if 'feedback_generated_time' in st.session_state:
                del st.session_state.feedback_generated_time
            st.rerun()

if __name__ == "__main__":
    main()