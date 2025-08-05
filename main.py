"""
AI Resume Feedback Bot - 메인 애플리케이션
"""

import streamlit as st
import sys
import os
from datetime import datetime

# app 폴더를 Python 경로에 추가
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from file_handler import handle_file_upload, get_file_info, clean_extracted_text, create_feedback_pdf, save_text_result, get_saved_files_list, cleanup_old_files
from sidebar import setup_sidebar
from feedback_generator import generate_feedback, generate_test_feedback, test_api_connections, generate_improvement_example, generate_full_improved_resume

def main():
    """메인 애플리케이션"""
    st.set_page_config(
        page_title="AI Resume Feedback Bot",
        page_icon="📝",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # 사이드바 설정
    sidebar_config = setup_sidebar()
    
    # 메인 헤더
    st.title("📝 AI Resume Feedback Bot")
    st.markdown("### 자기소개서를 업로드하고 AI 피드백을 받아보세요!")
    
    # 진행 상태 표시
    progress_container = st.container()
    with progress_container:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            model_choice = sidebar_config['model_choice']
            if model_choice == "OpenAI GPT" and sidebar_config['openai_available']:
                st.success("✅ OpenAI 준비됨")
            elif model_choice == "Google Gemini" and sidebar_config['gemini_available']:
                st.success("✅ Gemini 준비됨")
            else:
                st.error("❌ API 키 필요")
        
        with col2:
            if hasattr(st.session_state, 'uploaded_file') and st.session_state.uploaded_file:
                st.success("✅ 파일 업로드 완료")
            else:
                st.info("📁 파일 업로드 대기")
        
        with col3:
            if hasattr(st.session_state, 'extracted_text') and st.session_state.extracted_text:
                st.success("✅ 텍스트 추출 완료")
            else:
                st.info("📄 텍스트 추출 대기")
        
        with col4:
            if hasattr(st.session_state, 'improvement_example') and st.session_state.improvement_example:
                st.success("✅ 개선 예시 완료")
            elif hasattr(st.session_state, 'feedback_generated') and st.session_state.feedback_generated:
                st.info("🔧 개선 예시 대기")
            else:
                st.info("🤖 피드백 생성 대기")
    
    st.markdown("---")
    
    # 테스트 섹션 (개발용)
    with st.expander("🧪 개발자 테스트 도구"):
        st.markdown("### API 연결 테스트")
        
        test_col1, test_col2, test_col3 = st.columns(3)
        
        with test_col1:
            if st.button("🔗 API 연결 테스트"):
                results = test_api_connections()
                
                st.markdown("**연결 테스트 결과:**")
                for api_name, result in results.items():
                    if result['success']:
                        st.success(f"✅ {api_name.upper()}: {result['message']}")
                    else:
                        st.error(f"❌ {api_name.upper()}: {result['message']}")
        
        with test_col2:
            if st.button("📝 하드코딩 테스트"):
                model_choice = sidebar_config['model_choice']
                model_available = (
                    (model_choice == "OpenAI GPT" and sidebar_config['openai_available']) or
                    (model_choice == "Google Gemini" and sidebar_config['gemini_available'])
                )
                
                if model_available:
                    with st.spinner(f"{model_choice}로 테스트 피드백을 생성하고 있습니다..."):
                        feedback = generate_test_feedback()
                        if feedback:
                            st.session_state.test_feedback = feedback
                            st.success(f"✅ {model_choice}로 테스트 피드백이 생성되었습니다!")
                        else:
                            st.error("테스트 피드백 생성에 실패했습니다.")
                else:
                    st.error(f"{model_choice} API 키가 .env 파일에 설정되지 않았습니다.")
        
        with test_col3:
            if st.button("🗑️ 세션 초기화"):
                # 세션 상태 초기화
                keys_to_clear = ['uploaded_file', 'extracted_text', 'text_extracted', 
                               'feedback_generated', 'feedback_content', 'test_feedback',
                               'improvement_example', 'full_improved_resume', 'used_model', 
                               'pdf_generated', 'pdf_data', 'pdf_filename']
                for key in keys_to_clear:
                    if key in st.session_state:
                        del st.session_state[key]
                st.success("세션이 초기화되었습니다!")
                st.rerun()
        
        # 테스트 피드백 표시
        if hasattr(st.session_state, 'test_feedback') and st.session_state.test_feedback:
            st.markdown("### 🧪 테스트 피드백 결과")
            st.markdown(st.session_state.test_feedback)
    
    st.markdown("---")
    
    # 메인 컨텐츠 영역
    main_container = st.container()
    
    with main_container:
        # 파일 업로드 섹션
        st.markdown("## 📁 1단계: 파일 업로드")
        
        uploaded_file = st.file_uploader(
            "자기소개서 파일을 선택하세요",
            type=['pdf', 'docx', 'txt'],
            help="PDF, DOCX, TXT 파일을 지원합니다",
            key="file_uploader"
        )
        
        if uploaded_file:
            # 세션 상태에 저장
            st.session_state.uploaded_file = uploaded_file
            
            # 파일 정보 표시
            file_info = get_file_info(uploaded_file)
            
            st.success(f"✅ 파일 '{file_info['name']}'이 업로드되었습니다!")
            
            # 파일 정보를 카드 형태로 표시
            info_col1, info_col2, info_col3, info_col4 = st.columns(4)
            
            with info_col1:
                st.metric("📄 파일명", file_info['name'][:15] + "..." if len(file_info['name']) > 15 else file_info['name'])
            with info_col2:
                st.metric("📊 파일 크기", f"{file_info['size']:,} bytes")
            with info_col3:
                st.metric("🔧 파일 형식", file_info['extension'].upper())
            with info_col4:
                st.metric("📋 MIME 타입", file_info['type'].split('/')[-1])
            
            st.markdown("---")
            
            # 텍스트 추출 섹션
            st.markdown("## 📄 2단계: 텍스트 추출")
            
            extract_col1, extract_col2 = st.columns([3, 1])
            
            with extract_col1:
                st.info("파일에서 텍스트를 추출하여 AI 분석을 준비합니다.")
            
            with extract_col2:
                if st.button("📄 텍스트 추출", type="secondary", use_container_width=True):
                    with st.spinner("파일에서 텍스트를 추출하고 있습니다..."):
                        content, file_path = handle_file_upload(uploaded_file)
                        
                        if content:
                            st.session_state.extracted_text = content
                            st.session_state.file_path = file_path
                            st.session_state.text_extracted = True
                            st.rerun()
            
            # 텍스트 추출 결과 표시
            if hasattr(st.session_state, 'text_extracted') and st.session_state.text_extracted:
                if hasattr(st.session_state, 'extracted_text') and st.session_state.extracted_text:
                    
                    st.markdown("### 📄 추출된 텍스트")
                    
                    # 텍스트 정리
                    cleaned_text = clean_extracted_text(st.session_state.extracted_text)
                    
                    # 텍스트 통계
                    text_stats_col1, text_stats_col2, text_stats_col3 = st.columns(3)
                    
                    with text_stats_col1:
                        st.metric("📝 총 문자 수", f"{len(cleaned_text):,}")
                    with text_stats_col2:
                        word_count = len(cleaned_text.split())
                        st.metric("📖 단어 수", f"{word_count:,}")
                    with text_stats_col3:
                        line_count = len(cleaned_text.split('\n'))
                        st.metric("📄 줄 수", f"{line_count:,}")
                    
                    # 텍스트 미리보기
                    preview_text = cleaned_text[:500] + "..." if len(cleaned_text) > 500 else cleaned_text
                    st.text_area("📖 텍스트 미리보기 (처음 500자)", preview_text, height=200, disabled=True)
                    
                    # 전체 텍스트 보기 옵션
                    show_full_text = st.checkbox("📋 전체 텍스트 보기", help="전체 추출된 텍스트를 확인할 수 있습니다")
                    if show_full_text:
                        st.text_area("📄 전체 추출된 텍스트", cleaned_text, height=400, disabled=True)
                    
                    st.markdown("---")
                    
                    # 피드백 생성 섹션
                    st.markdown("## 🤖 3단계: AI 피드백 생성")
                    
                    feedback_col1, feedback_col2 = st.columns([3, 1])
                    
                    with feedback_col1:
                        current_settings = f"현재 설정: {sidebar_config['feedback_type']} (상세도: {sidebar_config['detail_level']}/5)"
                        st.info(f"선택된 설정으로 AI 피드백을 생성합니다. {current_settings}")
                    
                    with feedback_col2:
                        model_choice = sidebar_config['model_choice']
                        model_available = (
                            (model_choice == "OpenAI GPT" and sidebar_config['openai_available']) or
                            (model_choice == "Google Gemini" and sidebar_config['gemini_available'])
                        )
                        
                        if model_available:
                            if st.button("🤖 피드백 생성", type="primary", use_container_width=True):
                                with st.spinner(f"{model_choice}가 피드백을 생성하고 있습니다..."):
                                    # 선택된 모델로 API 호출
                                    feedback = generate_feedback(
                                        cleaned_text,
                                        sidebar_config['feedback_type'],
                                        sidebar_config['detail_level'],
                                        model_choice
                                    )
                                    
                                    if feedback:
                                        st.session_state.feedback_generated = True
                                        st.session_state.feedback_content = feedback
                                        st.session_state.used_model = model_choice
                                        st.rerun()
                        else:
                            st.error(f"{model_choice} API 키가 .env 파일에 설정되지 않았습니다")
                    
                    # 피드백 결과 표시
                    if hasattr(st.session_state, 'feedback_generated') and st.session_state.feedback_generated:
                        st.markdown("### 📋 AI 피드백 결과")
                        
                        # 사용된 모델 표시
                        if hasattr(st.session_state, 'used_model'):
                            st.info(f"🤖 {st.session_state.used_model}로 생성된 피드백입니다.")
                        
                        if hasattr(st.session_state, 'feedback_content'):
                            st.markdown(st.session_state.feedback_content)
                            
                            # 액션 버튼들
                            action_col1, action_col2, action_col3, action_col4 = st.columns(4)
                            
                            with action_col1:
                                # 개선 예시 생성 버튼
                                if st.button("🔧 개선 예시", type="secondary", use_container_width=True):
                                    model_choice = st.session_state.used_model if hasattr(st.session_state, 'used_model') else sidebar_config['model_choice']
                                    
                                    with st.spinner(f"{model_choice}가 개선 예시를 생성하고 있습니다..."):
                                        improvement_example = generate_improvement_example(
                                            cleaned_text,
                                            st.session_state.feedback_content,
                                            model_choice
                                        )
                                        
                                        if improvement_example:
                                            st.session_state.improvement_example = improvement_example
                                            st.rerun()
                            
                            with action_col2:
                                # 전체 개선안 생성 버튼
                                if st.button("🔄 전체 개선", type="secondary", use_container_width=True):
                                    model_choice = st.session_state.used_model if hasattr(st.session_state, 'used_model') else sidebar_config['model_choice']
                                    
                                    with st.spinner(f"{model_choice}가 전체 자기소개서를 개선하고 있습니다..."):
                                        full_improved_resume = generate_full_improved_resume(
                                            cleaned_text,
                                            st.session_state.feedback_content,
                                            model_choice
                                        )
                                        
                                        if full_improved_resume:
                                            st.session_state.full_improved_resume = full_improved_resume
                                            st.rerun()
                            
                            with action_col3:
                                # PDF 생성 및 저장 버튼
                                if st.button("📄 PDF 생성", type="secondary", use_container_width=True):
                                    model_used = st.session_state.used_model if hasattr(st.session_state, 'used_model') else sidebar_config['model_choice']
                                    original_filename = st.session_state.uploaded_file.name if hasattr(st.session_state, 'uploaded_file') else None
                                    improvement_example = st.session_state.improvement_example if hasattr(st.session_state, 'improvement_example') else None
                                    
                                    with st.spinner("PDF를 생성하고 저장하고 있습니다..."):
                                        full_improved_resume = st.session_state.full_improved_resume if hasattr(st.session_state, 'full_improved_resume') else None
                                        
                                        pdf_data, pdf_filename, pdf_path = create_feedback_pdf(
                                            st.session_state.feedback_content,
                                            improvement_example=improvement_example,
                                            full_improved_resume=full_improved_resume,
                                            original_filename=original_filename,
                                            model_used=model_used,
                                            feedback_type=sidebar_config['feedback_type'],
                                            detail_level=sidebar_config['detail_level']
                                        )
                                        
                                        if pdf_data:
                                            st.session_state.pdf_generated = True
                                            st.session_state.pdf_data = pdf_data
                                            st.session_state.pdf_filename = pdf_filename
                            
                            with action_col4:
                                # 텍스트 다운로드 버튼
                                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                                model_name = st.session_state.used_model.replace(" ", "_") if hasattr(st.session_state, 'used_model') else "AI"
                                filename = f"resume_feedback_{model_name}_{timestamp}.txt"
                                
                                st.download_button(
                                    label="📥 텍스트",
                                    data=st.session_state.feedback_content,
                                    file_name=filename,
                                    mime="text/plain",
                                    use_container_width=True
                                )
                            
                            # PDF 생성 완료 시 다운로드 버튼 표시
                            if hasattr(st.session_state, 'pdf_generated') and st.session_state.pdf_generated:
                                st.markdown("---")
                                st.success("✅ PDF가 성공적으로 생성되어 data/outputs/ 폴더에 저장되었습니다!")
                                
                                # PDF 다운로드 버튼
                                st.download_button(
                                    label="📥 생성된 PDF 다운로드",
                                    data=st.session_state.pdf_data,
                                    file_name=st.session_state.pdf_filename,
                                    mime="application/pdf",
                                    use_container_width=True
                                )
                            
                            # 개선 예시 표시
                            if hasattr(st.session_state, 'improvement_example') and st.session_state.improvement_example:
                                st.markdown("---")
                                st.markdown("### 🔧 개선 예시")
                                st.markdown(st.session_state.improvement_example)
                            
                            # 전체 개선안 표시
                            if hasattr(st.session_state, 'full_improved_resume') and st.session_state.full_improved_resume:
                                st.markdown("---")
                                st.markdown("### 🔄 전체 자기소개서 개선안")
                                st.markdown(st.session_state.full_improved_resume)
                                
                                # 개선된 자기소개서만 별도 다운로드
                                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                                model_name = st.session_state.used_model.replace(" ", "_") if hasattr(st.session_state, 'used_model') else "AI"
                                
                                st.download_button(
                                    label="📥 개선된 자기소개서 다운로드",
                                    data=st.session_state.full_improved_resume,
                                    file_name=f"improved_resume_{model_name}_{timestamp}.txt",
                                    mime="text/plain",
                                    use_container_width=True
                                )
                            
                            # 통합 다운로드 (모든 결과가 있을 때)
                            if (hasattr(st.session_state, 'improvement_example') and st.session_state.improvement_example) or \
                               (hasattr(st.session_state, 'full_improved_resume') and st.session_state.full_improved_resume):
                                
                                st.markdown("---")
                                st.markdown("### 📥 통합 다운로드")
                                
                                # 통합 내용 구성
                                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                                model_name = st.session_state.used_model.replace(" ", "_") if hasattr(st.session_state, 'used_model') else "AI"
                                
                                combined_content = f"""# 자기소개서 AI 분석 완전판

## 📋 AI 피드백 분석
{st.session_state.feedback_content}

---
"""
                                
                                if hasattr(st.session_state, 'improvement_example') and st.session_state.improvement_example:
                                    combined_content += f"""
## 🔧 개선 예시
{st.session_state.improvement_example}

---
"""
                                
                                if hasattr(st.session_state, 'full_improved_resume') and st.session_state.full_improved_resume:
                                    combined_content += f"""
## 🔄 전체 자기소개서 개선안
{st.session_state.full_improved_resume}

---
"""
                                
                                combined_content += f"""
## 📊 생성 정보
- 생성 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 사용 모델: {st.session_state.used_model if hasattr(st.session_state, 'used_model') else 'AI'}
- 피드백 유형: {sidebar_config['feedback_type']}
- 상세도: {sidebar_config['detail_level']}/5
- 원본 파일: {st.session_state.uploaded_file.name if hasattr(st.session_state, 'uploaded_file') else '알 수 없음'}

---
AI Resume Feedback Bot으로 생성된 완전한 분석 결과입니다.
"""
                                
                                download_col1, download_col2 = st.columns(2)
                                
                                with download_col1:
                                    st.download_button(
                                        label="📥 완전판 텍스트 다운로드",
                                        data=combined_content,
                                        file_name=f"resume_complete_{model_name}_{timestamp}.txt",
                                        mime="text/plain",
                                        use_container_width=True
                                    )
                                
                                with download_col2:
                                    # 완전판 PDF 생성 버튼
                                    if st.button("📄 완전판 PDF 생성", use_container_width=True):
                                        model_used = st.session_state.used_model if hasattr(st.session_state, 'used_model') else sidebar_config['model_choice']
                                        original_filename = st.session_state.uploaded_file.name if hasattr(st.session_state, 'uploaded_file') else None
                                        improvement_example = st.session_state.improvement_example if hasattr(st.session_state, 'improvement_example') else None
                                        
                                        with st.spinner("완전판 PDF를 생성하고 있습니다..."):
                                            full_improved_resume = st.session_state.full_improved_resume if hasattr(st.session_state, 'full_improved_resume') else None
                                            
                                            pdf_data, pdf_filename, pdf_path = create_feedback_pdf(
                                                st.session_state.feedback_content,
                                                improvement_example=improvement_example,
                                                full_improved_resume=full_improved_resume,
                                                original_filename=original_filename,
                                                model_used=model_used,
                                                feedback_type=sidebar_config['feedback_type'],
                                                detail_level=sidebar_config['detail_level']
                                            )
                                            
                                            if pdf_data:
                                                st.download_button(
                                                    label="📥 완전판 PDF 다운로드",
                                                    data=pdf_data,
                                                    file_name=pdf_filename,
                                                    mime="application/pdf",
                                                    use_container_width=True
                                                )

def generate_sample_feedback(config):
    """샘플 피드백 생성"""
    return f"""
**선택된 옵션:**
- 피드백 유형: {config['feedback_type']}
- 상세도: {config['detail_level']}/5

**📊 종합 분석 결과**

#### 1. 구조와 논리성 (4/5)
- ✅ 전체적인 구성이 체계적입니다
- ✅ 단락 간 연결성이 좋습니다
- ⚠️ 일부 논리적 흐름 개선 필요

#### 2. 내용의 구체성 (3/5)  
- ⚠️ 구체적인 경험 사례가 더 필요합니다
- ⚠️ 수치화된 성과를 추가하면 좋겠습니다
- ✅ 기본적인 경험은 잘 서술되어 있습니다

#### 3. 문법과 표현 (4/5)
- ✅ 전반적으로 문법이 정확합니다
- ⚠️ 일부 표현을 다듬으면 더 좋겠습니다
- ✅ 문체가 일관성 있게 유지되었습니다

#### 4. 전반적인 완성도 (4/5)
- ✅ 적절한 분량으로 작성되었습니다
- ✅ 핵심 메시지가 잘 전달됩니다
- ⚠️ 차별화 요소 강화 필요

**🎯 종합 점수: 15/20 (75점)**

**💡 핵심 개선사항:**
1. **구체적인 성과 수치 추가**: "매출 20% 증가", "고객 만족도 95%" 등
2. **차별화된 경험 강조**: 다른 지원자와 구별되는 독특한 경험
3. **표현력 향상**: 더 생동감 있고 임팩트 있는 표현 사용

**📝 추천 수정 방향:**
- 각 경험에 구체적인 수치나 결과 추가
- 개인의 성장 과정과 학습한 점 명시
- 해당 직무와의 연관성 더욱 강화
"""

if __name__ == "__main__":
    main()