"""
GPT 피드백 생성 로직
"""

import openai
import google.generativeai as genai
import streamlit as st
import os
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

def load_prompt_template():
    """프롬프트 템플릿 로드"""
    try:
        with open("prompts/feedback_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        st.error("프롬프트 템플릿 파일을 찾을 수 없습니다.")
        return None
    except Exception as e:
        st.error(f"프롬프트 템플릿 로드 중 오류: {str(e)}")
        return None

def get_api_keys():
    """환경변수에서 API 키들을 가져오기"""
    return {
        'openai': os.getenv('OPENAI_API_KEY'),
        'gemini': os.getenv('GEMINI_API_KEY')
    }

def validate_openai_key(api_key):
    """OpenAI API 키 유효성 검사"""
    if not api_key:
        return False, "OpenAI API 키가 설정되지 않았습니다."
    
    if not api_key.startswith('sk-'):
        return False, "올바른 OpenAI API 키 형식이 아닙니다."
    
    if len(api_key) < 20:
        return False, "OpenAI API 키가 너무 짧습니다."
    
    return True, "OpenAI API 키가 유효합니다."

def validate_gemini_key(api_key):
    """Gemini API 키 유효성 검사"""
    if not api_key:
        return False, "Gemini API 키가 설정되지 않았습니다."
    
    if not api_key.startswith('AIza'):
        return False, "올바른 Gemini API 키 형식이 아닙니다."
    
    if len(api_key) < 30:
        return False, "Gemini API 키가 너무 짧습니다."
    
    return True, "Gemini API 키가 유효합니다."

def generate_feedback_openai(resume_content, feedback_type, detail_level):
    """OpenAI를 사용한 피드백 생성"""
    api_keys = get_api_keys()
    openai_key = api_keys['openai']
    
    is_valid, message = validate_openai_key(openai_key)
    if not is_valid:
        st.error(f"OpenAI API 키 오류: {message}")
        return None
    
    try:
        # 프롬프트 템플릿 로드
        prompt_template = load_prompt_template()
        if not prompt_template:
            return None
        
        # 프롬프트 구성
        system_prompt = prompt_template.format(
            feedback_type=feedback_type,
            detail_level=detail_level
        )
        
        # OpenAI 클라이언트 설정
        client = openai.OpenAI(api_key=openai_key)
        
        # 사용자 메시지 구성
        user_message = f"""다음 자기소개서를 분석해주세요:

=== 자기소개서 내용 ===
{resume_content}
=== 분석 요청 ===
위 자기소개서를 '{feedback_type}' 관점에서 상세도 {detail_level}/5 수준으로 분석해주세요."""

        # GPT API 호출
        with st.spinner("OpenAI GPT를 호출하고 있습니다..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=2500,
                top_p=1,
                frequency_penalty=0,
                presence_penalty=0
            )
        
        feedback = response.choices[0].message.content
        
        # 사용량 정보 표시
        if hasattr(response, 'usage'):
            usage = response.usage
            st.info(f"🤖 OpenAI 토큰 사용량 - 입력: {usage.prompt_tokens}, 출력: {usage.completion_tokens}, 총: {usage.total_tokens}")
        
        return feedback
        
    except openai.AuthenticationError:
        st.error("❌ OpenAI API 키가 유효하지 않습니다.")
        return None
    except openai.RateLimitError:
        st.error("❌ OpenAI API 사용량 한도를 초과했습니다. 잠시 후 다시 시도해주세요.")
        return None
    except openai.APIConnectionError:
        st.error("❌ OpenAI API 연결에 실패했습니다. 인터넷 연결을 확인해주세요.")
        return None
    except Exception as e:
        st.error(f"❌ OpenAI 피드백 생성 중 오류: {str(e)}")
        return None

def generate_feedback_gemini(resume_content, feedback_type, detail_level):
    """Gemini를 사용한 피드백 생성"""
    api_keys = get_api_keys()
    gemini_key = api_keys['gemini']
    
    is_valid, message = validate_gemini_key(gemini_key)
    if not is_valid:
        st.error(f"Gemini API 키 오류: {message}")
        return None
    
    try:
        # 프롬프트 템플릿 로드
        prompt_template = load_prompt_template()
        if not prompt_template:
            return None
        
        # Gemini 설정
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # 프롬프트 구성
        full_prompt = prompt_template.format(
            feedback_type=feedback_type,
            detail_level=detail_level
        )
        
        user_message = f"""{full_prompt}

다음 자기소개서를 분석해주세요:

=== 자기소개서 내용 ===
{resume_content}
=== 분석 요청 ===
위 자기소개서를 '{feedback_type}' 관점에서 상세도 {detail_level}/5 수준으로 분석해주세요."""

        # Gemini API 호출
        with st.spinner("Google Gemini를 호출하고 있습니다..."):
            response = model.generate_content(
                user_message,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2500,
                )
            )
        
        feedback = response.text
        st.info("🤖 Google Gemini로 피드백을 생성했습니다.")
        
        return feedback
        
    except Exception as e:
        st.error(f"❌ Gemini 피드백 생성 중 오류: {str(e)}")
        return None

def generate_feedback(resume_content, feedback_type=None, detail_level=None, model_choice=None):
    """자기소개서 내용을 분석하여 피드백 생성"""
    
    # 피드백 옵션 설정
    if not feedback_type:
        feedback_type = getattr(st.session_state, 'feedback_type', '종합 피드백')
    if not detail_level:
        detail_level = getattr(st.session_state, 'detail_level', 3)
    if not model_choice:
        model_choice = getattr(st.session_state, 'model_choice', 'OpenAI GPT')
    
    # 선택된 모델에 따라 피드백 생성
    if model_choice == 'OpenAI GPT':
        return generate_feedback_openai(resume_content, feedback_type, detail_level)
    elif model_choice == 'Google Gemini':
        return generate_feedback_gemini(resume_content, feedback_type, detail_level)
    else:
        st.error("지원하지 않는 모델입니다.")
        return None

def generate_test_feedback():
    """테스트용 하드코딩된 피드백 생성"""
    test_resume = """
    저는 컴퓨터공학을 전공하며 소프트웨어 개발에 대한 열정을 키워왔습니다. 
    대학교 재학 중 다양한 프로젝트를 통해 실무 경험을 쌓았으며, 
    특히 웹 개발 분야에서 React와 Node.js를 활용한 풀스택 개발 경험이 있습니다.
    
    팀 프로젝트에서는 항상 적극적으로 참여하여 팀원들과의 소통을 중시하며, 
    문제 해결 능력과 창의적 사고를 바탕으로 혁신적인 솔루션을 제시해왔습니다.
    
    앞으로도 지속적인 학습과 성장을 통해 회사의 발전에 기여하고 싶습니다.
    """
    
    return generate_feedback(test_resume)

def generate_improvement_example(original_text, feedback_content, model_choice=None):
    """피드백을 반영한 개선 예시 생성"""
    if not model_choice:
        model_choice = getattr(st.session_state, 'model_choice', 'OpenAI GPT')
    
    # 선택된 모델에 따라 개선 예시 생성
    if model_choice == 'OpenAI GPT':
        return generate_improvement_example_openai(original_text, feedback_content)
    elif model_choice == 'Google Gemini':
        return generate_improvement_example_gemini(original_text, feedback_content)
    else:
        st.error("지원하지 않는 모델입니다.")
        return None

def generate_full_improved_resume(original_text, feedback_content, model_choice=None):
    """피드백을 반영한 전체 자기소개서 개선"""
    if not model_choice:
        model_choice = getattr(st.session_state, 'model_choice', 'OpenAI GPT')
    
    # 선택된 모델에 따라 전체 개선안 생성
    if model_choice == 'OpenAI GPT':
        return generate_full_improved_resume_openai(original_text, feedback_content)
    elif model_choice == 'Google Gemini':
        return generate_full_improved_resume_gemini(original_text, feedback_content)
    else:
        st.error("지원하지 않는 모델입니다.")
        return None

def generate_improvement_example_openai(original_text, feedback_content):
    """OpenAI를 사용한 개선 예시 생성"""
    api_keys = get_api_keys()
    openai_key = api_keys['openai']
    
    is_valid, message = validate_openai_key(openai_key)
    if not is_valid:
        st.error(f"OpenAI API 키 오류: {message}")
        return None
    
    try:
        client = openai.OpenAI(api_key=openai_key)
        
        system_prompt = """당신은 자기소개서 개선 전문가입니다. 
주어진 피드백을 바탕으로 원본 자기소개서의 일부를 실제로 개선한 예시를 제공해주세요.

다음 형식으로 응답해주세요:

## 📝 개선 예시

### 🔴 수정 전 (원본)
[원본에서 가장 개선이 필요한 부분을 인용]

### 🟢 수정 후 (개선안)
[피드백을 반영하여 실제로 개선된 문장]

### 💡 개선 포인트
- [구체적인 개선 사항 1]
- [구체적인 개선 사항 2]
- [구체적인 개선 사항 3]

### 📋 추가 개선 제안
[다른 부분에 대한 간단한 개선 방향]

실제 사용할 수 있는 구체적이고 실용적인 개선안을 제시해주세요."""

        user_message = f"""다음은 원본 자기소개서입니다:

=== 원본 자기소개서 ===
{original_text}

=== 생성된 피드백 ===
{feedback_content}

위 피드백을 바탕으로 원본 자기소개서의 일부를 실제로 개선한 구체적인 예시를 제공해주세요."""

        with st.spinner("개선 예시를 생성하고 있습니다..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=2000,
                top_p=1,
                frequency_penalty=0,
                presence_penalty=0
            )
        
        improvement_example = response.choices[0].message.content
        
        # 사용량 정보 표시
        if hasattr(response, 'usage'):
            usage = response.usage
            st.info(f"🔧 개선 예시 생성 - 토큰 사용량: {usage.total_tokens}")
        
        return improvement_example
        
    except Exception as e:
        st.error(f"❌ 개선 예시 생성 중 오류: {str(e)}")
        return None

def generate_full_improved_resume_openai(original_text, feedback_content):
    """OpenAI를 사용한 전체 자기소개서 개선"""
    api_keys = get_api_keys()
    openai_key = api_keys['openai']
    
    is_valid, message = validate_openai_key(openai_key)
    if not is_valid:
        st.error(f"OpenAI API 키 오류: {message}")
        return None
    
    try:
        client = openai.OpenAI(api_key=openai_key)
        
        system_prompt = """당신은 자기소개서 개선 전문가입니다. 
주어진 피드백을 바탕으로 원본 자기소개서 전체를 개선해주세요.

다음 형식으로 응답해주세요:

## 🔄 전체 자기소개서 개선안

### 📋 개선 원칙
- [적용한 주요 개선 원칙 3가지]

### ✨ 개선된 자기소개서
[피드백을 모두 반영하여 완전히 개선된 자기소개서 전문]

### 🎯 주요 변경사항
- **구조 개선**: [구조적 변경사항]
- **내용 강화**: [내용적 변경사항]  
- **표현 개선**: [표현적 변경사항]

### 💡 추가 권장사항
[더 나은 자기소개서를 위한 추가 조언]

원본의 핵심 내용과 개성은 유지하면서, 피드백을 모두 반영한 완성도 높은 자기소개서를 작성해주세요."""

        user_message = f"""다음은 원본 자기소개서입니다:

=== 원본 자기소개서 ===
{original_text}

=== 생성된 피드백 ===
{feedback_content}

위 피드백을 모두 반영하여 원본 자기소개서 전체를 개선해주세요. 
원본의 핵심 내용과 개성은 유지하되, 피드백에서 지적된 모든 문제점을 해결한 완전한 개선안을 제공해주세요."""

        with st.spinner("전체 자기소개서를 개선하고 있습니다..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=3000,
                top_p=1,
                frequency_penalty=0,
                presence_penalty=0
            )
        
        full_improved_resume = response.choices[0].message.content
        
        # 사용량 정보 표시
        if hasattr(response, 'usage'):
            usage = response.usage
            st.info(f"🔄 전체 개선안 생성 - 토큰 사용량: {usage.total_tokens}")
        
        return full_improved_resume
        
    except Exception as e:
        st.error(f"❌ 전체 개선안 생성 중 오류: {str(e)}")
        return None

def generate_improvement_example_gemini(original_text, feedback_content):
    """Gemini를 사용한 개선 예시 생성"""
    api_keys = get_api_keys()
    gemini_key = api_keys['gemini']
    
    is_valid, message = validate_gemini_key(gemini_key)
    if not is_valid:
        st.error(f"Gemini API 키 오류: {message}")
        return None
    
    try:
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""당신은 자기소개서 개선 전문가입니다. 
주어진 피드백을 바탕으로 원본 자기소개서의 일부를 실제로 개선한 예시를 제공해주세요.

다음 형식으로 응답해주세요:

## 📝 개선 예시

### 🔴 수정 전 (원본)
[원본에서 가장 개선이 필요한 부분을 인용]

### 🟢 수정 후 (개선안)
[피드백을 반영하여 실제로 개선된 문장]

### 💡 개선 포인트
- [구체적인 개선 사항 1]
- [구체적인 개선 사항 2]
- [구체적인 개선 사항 3]

### 📋 추가 개선 제안
[다른 부분에 대한 간단한 개선 방향]

=== 원본 자기소개서 ===
{original_text}

=== 생성된 피드백 ===
{feedback_content}

위 피드백을 바탕으로 원본 자기소개서의 일부를 실제로 개선한 구체적인 예시를 제공해주세요."""

        with st.spinner("Gemini로 개선 예시를 생성하고 있습니다..."):
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                )
            )
        
        improvement_example = response.text
        st.info("🔧 Gemini로 개선 예시를 생성했습니다.")
        
        return improvement_example
        
    except Exception as e:
        st.error(f"❌ Gemini 개선 예시 생성 중 오류: {str(e)}")
        return None

def generate_full_improved_resume_gemini(original_text, feedback_content):
    """Gemini를 사용한 전체 자기소개서 개선"""
    api_keys = get_api_keys()
    gemini_key = api_keys['gemini']
    
    is_valid, message = validate_gemini_key(gemini_key)
    if not is_valid:
        st.error(f"Gemini API 키 오류: {message}")
        return None
    
    try:
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""당신은 자기소개서 개선 전문가입니다. 
주어진 피드백을 바탕으로 원본 자기소개서 전체를 개선해주세요.

다음 형식으로 응답해주세요:

## 🔄 전체 자기소개서 개선안

### 📋 개선 원칙
- [적용한 주요 개선 원칙 3가지]

### ✨ 개선된 자기소개서
[피드백을 모두 반영하여 완전히 개선된 자기소개서 전문]

### 🎯 주요 변경사항
- **구조 개선**: [구조적 변경사항]
- **내용 강화**: [내용적 변경사항]  
- **표현 개선**: [표현적 변경사항]

### 💡 추가 권장사항
[더 나은 자기소개서를 위한 추가 조언]

=== 원본 자기소개서 ===
{original_text}

=== 생성된 피드백 ===
{feedback_content}

위 피드백을 모두 반영하여 원본 자기소개서 전체를 개선해주세요. 
원본의 핵심 내용과 개성은 유지하되, 피드백에서 지적된 모든 문제점을 해결한 완전한 개선안을 제공해주세요."""

        with st.spinner("Gemini로 전체 자기소개서를 개선하고 있습니다..."):
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=3000,
                )
            )
        
        full_improved_resume = response.text
        st.info("🔄 Gemini로 전체 개선안을 생성했습니다.")
        
        return full_improved_resume
        
    except Exception as e:
        st.error(f"❌ Gemini 전체 개선안 생성 중 오류: {str(e)}")
        return None

def get_feedback_summary(feedback):
    """피드백 요약 생성"""
    if not feedback:
        return None
    
    api_keys = get_api_keys()
    openai_key = api_keys['openai']
    
    if not openai_key:
        return None
        
    try:
        client = openai.OpenAI(api_key=openai_key)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "다음 피드백을 3줄로 간단히 요약해주세요. 핵심 포인트만 포함하세요."},
                {"role": "user", "content": feedback}
            ],
            temperature=0.5,
            max_tokens=300
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        st.error(f"요약 생성 중 오류: {str(e)}")
        return None

def test_openai_connection():
    """OpenAI API 연결 테스트"""
    api_keys = get_api_keys()
    openai_key = api_keys['openai']
    
    if not openai_key:
        return False, "OpenAI API 키가 .env 파일에 설정되지 않았습니다."
    
    try:
        client = openai.OpenAI(api_key=openai_key)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": "Hello, this is a connection test."}
            ],
            max_tokens=10
        )
        
        return True, "OpenAI API 연결이 성공했습니다."
        
    except openai.AuthenticationError:
        return False, "OpenAI API 키가 유효하지 않습니다."
    except Exception as e:
        return False, f"OpenAI 연결 테스트 실패: {str(e)}"

def test_gemini_connection():
    """Gemini API 연결 테스트"""
    api_keys = get_api_keys()
    gemini_key = api_keys['gemini']
    
    if not gemini_key:
        return False, "Gemini API 키가 .env 파일에 설정되지 않았습니다."
    
    try:
        genai.configure(api_key=gemini_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        response = model.generate_content(
            "Hello, this is a connection test.",
            generation_config=genai.types.GenerationConfig(max_output_tokens=10)
        )
        
        return True, "Gemini API 연결이 성공했습니다."
        
    except Exception as e:
        return False, f"Gemini 연결 테스트 실패: {str(e)}"

def test_api_connections():
    """모든 API 연결 테스트"""
    results = {}
    
    # OpenAI 테스트
    openai_success, openai_message = test_openai_connection()
    results['openai'] = {'success': openai_success, 'message': openai_message}
    
    # Gemini 테스트
    gemini_success, gemini_message = test_gemini_connection()
    results['gemini'] = {'success': gemini_success, 'message': gemini_message}
    
    return results