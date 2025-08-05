"""
사이드바 구성 요소
"""

import streamlit as st
import os
from datetime import datetime

def setup_sidebar():
    """사이드바 설정"""
    with st.sidebar:
        # 로고 표시
        logo_path = "assets/LanoChat_Logo.png"
        if os.path.exists(logo_path):
            st.image(logo_path, width=200)
            st.markdown("### 🤖 AI Resume Feedback Bot")
        else:
            st.markdown("### 📝 AI Resume Feedback Bot")
            st.info("💡 로고 파일을 찾을 수 없습니다: assets/LanoChat_Logo.png")
        
        st.markdown("---")
        
        # API 설정
        st.markdown("## ⚙️ API 설정")
        
        # .env 파일에서 API 키 상태 확인
        from dotenv import load_dotenv
        load_dotenv()
        
        openai_key = os.getenv('OPENAI_API_KEY')
        gemini_key = os.getenv('GEMINI_API_KEY')
        
        # API 키 상태를 더 시각적으로 표시
        st.markdown("### 🔑 API 키 상태")
        
        # OpenAI 상태
        if openai_key:
            st.markdown("""
            <div style="
                background-color: #d4edda;
                color: #155724;
                padding: 0.75rem;
                border-radius: 5px;
                border-left: 4px solid #28a745;
                margin: 0.5rem 0;
            ">
                ✅ <strong>OpenAI GPT</strong>: 사용 가능
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background-color: #f8d7da;
                color: #721c24;
                padding: 0.75rem;
                border-radius: 5px;
                border-left: 4px solid #dc3545;
                margin: 0.5rem 0;
            ">
                ❌ <strong>OpenAI GPT</strong>: API 키 없음
            </div>
            """, unsafe_allow_html=True)
        
        # Gemini 상태
        if gemini_key:
            st.markdown("""
            <div style="
                background-color: #d4edda;
                color: #155724;
                padding: 0.75rem;
                border-radius: 5px;
                border-left: 4px solid #28a745;
                margin: 0.5rem 0;
            ">
                ✅ <strong>Google Gemini</strong>: 사용 가능
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background-color: #f8d7da;
                color: #721c24;
                padding: 0.75rem;
                border-radius: 5px;
                border-left: 4px solid #dc3545;
                margin: 0.5rem 0;
            ">
                ❌ <strong>Google Gemini</strong>: API 키 없음
            </div>
            """, unsafe_allow_html=True)
        
        # 모델 선택
        model_choice = st.selectbox(
            "AI 모델 선택",
            ["OpenAI GPT", "Google Gemini"],
            help="사용할 AI 모델을 선택하세요"
        )
        
        st.session_state.model_choice = model_choice
        
        # 선택된 모델의 API 키 상태 확인
        if model_choice == "OpenAI GPT" and not openai_key:
            st.warning("⚠️ .env 파일에 OPENAI_API_KEY를 설정해주세요")
        elif model_choice == "Google Gemini" and not gemini_key:
            st.warning("⚠️ .env 파일에 GEMINI_API_KEY를 설정해주세요")
        else:
            st.info(f"🤖 {model_choice} 모델이 선택되었습니다")
        
        st.markdown("---")
        
        # 피드백 옵션
        st.markdown("## 📝 피드백 옵션")
        
        # 피드백 유형 선택을 더 시각적으로 개선
        st.markdown("### 🎯 피드백 유형")
        feedback_type = st.selectbox(
            "분석 유형을 선택하세요",
            ["종합 피드백", "구조 분석", "내용 개선", "문법 검토"],
            help="원하는 피드백 유형을 선택하세요"
        )
        
        # 피드백 유형별 설명
        feedback_descriptions = {
            "종합 피드백": "📋 전체적인 구조, 내용, 표현을 종합적으로 분석합니다",
            "구조 분석": "🏗️ 자기소개서의 구성과 논리적 흐름을 중점적으로 분석합니다",
            "내용 개선": "✍️ 내용의 구체성과 설득력 향상에 집중합니다",
            "문법 검토": "📝 맞춤법, 문법, 표현의 정확성을 중점적으로 검토합니다"
        }
        
        st.markdown(f"""
        <div style="
            background-color: #e3f2fd;
            color: #0d47a1;
            padding: 0.75rem;
            border-radius: 5px;
            border-left: 4px solid #2196f3;
            margin: 0.5rem 0;
            font-size: 0.9rem;
        ">
            {feedback_descriptions[feedback_type]}
        </div>
        """, unsafe_allow_html=True)
        
        # 상세도 슬라이더
        st.markdown("### 📊 상세도 설정")
        detail_level = st.slider(
            "피드백 상세도",
            min_value=1,
            max_value=5,
            value=3,
            help="1: 간단한 피드백, 5: 매우 상세한 피드백"
        )
        
        # 상세도별 설명
        detail_descriptions = {
            1: "🔸 핵심 포인트만 간단히",
            2: "🔸 주요 개선점 위주로",
            3: "🔸 균형잡힌 상세 분석",
            4: "🔸 구체적이고 상세한 분석",
            5: "🔸 매우 상세하고 전문적인 분석"
        }
        
        st.markdown(f"""
        <div style="
            background-color: #f3e5f5;
            color: #4a148c;
            padding: 0.5rem;
            border-radius: 5px;
            margin: 0.5rem 0;
            font-size: 0.85rem;
            text-align: center;
        ">
            {detail_descriptions[detail_level]}
        </div>
        """, unsafe_allow_html=True)
        
        # 세션 상태에 저장
        st.session_state.feedback_type = feedback_type
        st.session_state.detail_level = detail_level
        
        st.markdown("---")
        
        # 시스템 상태
        st.markdown("## 📊 시스템 상태")
        
        # 시스템 상태를 카드 형태로 표시
        col1, col2 = st.columns(2)
        
        with col1:
            # 선택된 모델 상태
            if model_choice == "OpenAI GPT":
                model_status = "🟢 준비됨" if openai_key else "🔴 설정 필요"
                model_color = "#d4edda" if openai_key else "#f8d7da"
            else:  # Google Gemini
                model_status = "🟢 준비됨" if gemini_key else "🔴 설정 필요"
                model_color = "#d4edda" if gemini_key else "#f8d7da"
            
            st.markdown(f"""
            <div style="
                background-color: {model_color};
                padding: 1rem;
                border-radius: 8px;
                margin: 0.5rem 0;
                text-align: center;
            ">
                <strong>🤖 AI 모델</strong><br>
                {model_choice}<br>
                <small>{model_status}</small>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # 피드백 상태
            feedback_status = "🟢 생성됨" if hasattr(st.session_state, 'feedback') and st.session_state.feedback else "⚪ 대기 중"
            feedback_color = "#d4edda" if hasattr(st.session_state, 'feedback') and st.session_state.feedback else "#e2e3e5"
            
            st.markdown(f"""
            <div style="
                background-color: {feedback_color};
                padding: 1rem;
                border-radius: 8px;
                margin: 0.5rem 0;
                text-align: center;
            ">
                <strong>📋 피드백</strong><br>
                {feedback_type}<br>
                <small>{feedback_status}</small>
            </div>
            """, unsafe_allow_html=True)
        
        # 추가 상태 정보
        if hasattr(st.session_state, 'feedback') and st.session_state.feedback:
            feedback_length = len(st.session_state.feedback)
            st.markdown(f"""
            <div style="
                background-color: #e3f2fd;
                color: #0d47a1;
                padding: 0.75rem;
                border-radius: 5px;
                margin: 0.5rem 0;
                text-align: center;
                font-size: 0.9rem;
            ">
                📊 생성된 피드백: <strong>{feedback_length:,} 문자</strong>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        

        

        
        st.markdown("---")
        
        # 도움말 및 정보
        st.markdown("## ℹ️ 사용 가이드")
        
        with st.expander("📖 사용 방법", expanded=False):
            st.markdown("""
            ### 🚀 빠른 시작 가이드
            
            **1단계**: 🔑 API 키 설정  
            - `.env` 파일에 API 키 추가
            - OpenAI 또는 Gemini 중 선택
            
            **2단계**: ⚙️ 피드백 옵션 설정  
            - 피드백 유형 선택 (종합/구조/내용/문법)
            - 상세도 조절 (1-5단계)
            
            **3단계**: 📁 파일 업로드  
            - PDF, DOCX, TXT 파일 지원
            - 드래그 앤 드롭 또는 클릭하여 선택
            
            **4단계**: 🤖 AI 피드백 생성  
            - "AI 피드백 생성" 버튼 클릭
            - 진행 상황 실시간 확인
            
            **5단계**: 📥 결과 다운로드  
            - PDF 또는 텍스트 파일로 저장
            - 새로운 분석을 위한 초기화
            """)
        
        with st.expander("🔧 지원 파일 형식", expanded=False):
            st.markdown("### 📄 업로드 가능한 파일")
            
            # HTML 표로 깔끔하게 표시
            st.markdown("""
            <table class="sidebar-table">
                <thead>
                    <tr>
                        <th>형식</th>
                        <th>확장자</th>
                        <th>설명</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><strong>PDF</strong></td>
                        <td><code>.pdf</code></td>
                        <td>텍스트 기반 PDF 파일</td>
                    </tr>
                    <tr>
                        <td><strong>Word</strong></td>
                        <td><code>.docx</code></td>
                        <td>Microsoft Word 문서</td>
                    </tr>
                    <tr>
                        <td><strong>텍스트</strong></td>
                        <td><code>.txt</code></td>
                        <td>일반 텍스트 파일</td>
                    </tr>
                </tbody>
            </table>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            ### ⚠️ 주의사항
            - 이미지 기반 PDF는 지원하지 않습니다
            - 파일 크기는 10MB 이하를 권장합니다
            - 한글 인코딩(UTF-8)을 권장합니다
            """)
        
        with st.expander("💡 효과적인 사용 팁", expanded=False):
            st.markdown("""
            ### 🎯 더 나은 피드백을 위한 팁
            
            **📝 자기소개서 작성 시:**
            - 명확하고 구체적인 내용 작성
            - 논리적인 구조와 흐름 유지
            - 맞춤법과 문법 사전 검토
            
            **⚙️ 설정 최적화:**
            - 첫 분석: 종합 피드백 + 상세도 3
            - 구조 개선: 구조 분석 + 상세도 4
            - 최종 검토: 문법 검토 + 상세도 5
            
            **🔄 반복 개선:**
            - 피드백 적용 후 재분석
            - 다른 AI 모델로 교차 검증
            - 단계별 개선으로 품질 향상
            """)
        
        # 개발자 테스트 도구 (필요시 활성화)
        # with st.expander("📁 저장된 파일 관리"):
        #     from file_handler import get_saved_files_list, cleanup_old_files
        #     
        #     # 저장된 파일 목록
        #     saved_files = get_saved_files_list()
        #     
        #     if saved_files:
        #         st.markdown(f"**총 {len(saved_files)}개의 파일이 저장되어 있습니다.**")
        #         
        #         # 최근 5개 파일만 표시
        #         recent_files = saved_files[:5]
        #         for file_info in recent_files:
        #             file_size_mb = file_info['size'] / 1024 / 1024
        #             st.markdown(f"• **{file_info['name']}**")
        #             st.markdown(f"  📅 {file_info['modified'].strftime('%Y-%m-%d %H:%M')} | 📊 {file_size_mb:.2f}MB")
        #         
        #         if len(saved_files) > 5:
        #             st.markdown(f"... 외 {len(saved_files) - 5}개 파일")
        #         
        #         # 파일 정리 버튼
        #         col1, col2 = st.columns(2)
        #         with col1:
        #             if st.button("🧹 30일 이상 파일 정리", help="30일 이상 된 파일을 삭제합니다"):
        #                 cleaned_count = cleanup_old_files(30)
        #                 if cleaned_count > 0:
        #                     st.success(f"✅ {cleaned_count}개 파일이 정리되었습니다")
        #                 else:
        #                     st.info("정리할 파일이 없습니다")
        #         
        #         with col2:
        #             if st.button("📂 폴더 열기", help="data/outputs 폴더를 탐색기에서 엽니다"):
        #                 import subprocess
        #                 import platform
        #                 
        #                 output_dir = os.path.abspath("data/outputs")
        #                 try:
        #                     if platform.system() == "Windows":
        #                         subprocess.run(["explorer", output_dir])
        #                     elif platform.system() == "Darwin":  # macOS
        #                         subprocess.run(["open", output_dir])
        #                     else:  # Linux
        #                         subprocess.run(["xdg-open", output_dir])
        #                     st.success("📂 폴더가 열렸습니다")
        #                 except:
        #                     st.info(f"📁 저장 위치: {output_dir}")
        #     else:
        #         st.info("저장된 파일이 없습니다.")
        
        # 개발자 도구 활성화가 필요한 경우 위의 주석을 해제하세요
    
    return {
        'model_choice': model_choice,
        'openai_available': bool(openai_key),
        'gemini_available': bool(gemini_key),
        'feedback_type': feedback_type,
        'detail_level': detail_level
    }