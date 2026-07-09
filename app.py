import streamlit as st
from collections import Counter
import pandas as pd

st.set_page_config(page_title="사회·윤리 밸런스 게임", page_icon="⚖️", layout="wide")

st.markdown("""
# ⚖️ 밸런스 게임으로 배우는 사회문화와 윤리
### 선택을 통해 자신의 사회관·윤리관을 알아보세요!
""")

social_questions = [
    ("과잠 논쟁","단결력이 우선","개인의 자유가 우선","사회 실재론","집단의 가치와 소속감을 중시","사회 명목론","개인의 자유와 선택을 우선"),
    ("부모님 프사 논쟁","그냥 둔다","당장 내리라고 한다","전통 가치 유지","가족관계와 전통 존중","문화 지체","기술 발전에 비해 인식 변화가 느림"),
    ("친구가 비번 뚫고 들어옴","봐준다","신고한다","덕 윤리","우정과 배려를 중시","의무론·사회 명목론","규칙과 권리를 우선"),
    ("알바 중 친구 특혜 요구","몰래 해준다","규정대로 한다","일차적 관계","친밀한 관계 중시","이차적 관계","역할과 규칙 중시"),
    ("데이트 쿠폰 사용","호감","정떨어짐","합리적 선택","효율과 경제성 중시","상징적 가치","분위기와 감정 중시"),
    ("조별과제 무임승차","참는다","교수님께 알린다","공리주의","전체 결과를 고려","응보적 정의","잘못에 맞는 책임 강조"),
    ("월200 행복 vs 월2000 노동","행복","돈","주관적 안녕감","삶의 만족을 중시","성취 지향","미래 보상과 성공 중시")
]

ethics_questions = [
    ("애인과 절친이 결혼","인연 정리","행복을 빌어준다","스토아학파","감정보다 평정심 중시","예수","용서와 사랑 강조"),
    ("100억 받고 산속 생활","받는다","안 받는다","노자","자연스러운 삶 추구","아리스토텔레스","사회적 관계 속 행복 추구"),
    ("희귀 새 보호","곤충을 죽인다","죽이지 않는다","레오폴드","생태계 전체 중시","싱어","개별 생명체의 고통 중시"),
    ("100억의 절반 세금","반대","찬성","노직","소유권과 자유 강조","롤스","사회적 약자 배려"),
    ("연쇄살인범 처벌","사형","종신노역형","칸트","응보주의","베카리아","범죄 예방 효과 중시")
]

results=[]

tab1, tab2 = st.tabs(["🏛️ 사회문화", "📖 생활과 윤리"])

with tab1:
    st.header("사회문화 영역")
    for i,q in enumerate(social_questions):
        choice=st.radio(
            q[0],
            [f"A. {q[1]}",f"B. {q[2]}"],
            key=f"s{i}"
        )
        results.append(q[3] if choice.startswith("A") else q[5])

with tab2:
    st.header("생활과 윤리 영역")
    for i,q in enumerate(ethics_questions):
        choice=st.radio(
            q[0],
            [f"A. {q[1]}",f"B. {q[2]}"],
            key=f"e{i}"
        )
        results.append(q[3] if choice.startswith("A") else q[5])

if st.button("🔍 나의 사회·윤리 성향 분석"):
    st.header("📊 분석 결과")

    counter=Counter(results)

    top=counter.most_common(3)

    st.subheader("당신의 핵심 성향 TOP 3")
    for idx,(name,count) in enumerate(top,1):
        st.write(f"{idx}. **{name}** ({count}회)")

    df=pd.DataFrame({
        "이론/사상":[k for k,v in counter.items()],
        "횟수":[v for k,v in counter.items()]
    })

    st.bar_chart(df.set_index("이론/사상"))

    st.divider()

    if "롤스" in counter:
        st.success("🤝 공동체와 사회적 약자를 고려하는 성향이 있습니다.")
    if "노직" in counter:
        st.success("🗽 개인의 자유와 권리를 중요하게 생각합니다.")
    if "사회 실재론" in counter:
        st.success("🏫 집단의 가치와 소속감을 중시합니다.")
    if "사회 명목론" in counter:
        st.success("👤 개인의 자유와 선택을 중시합니다.")
    if "공리주의" in counter:
        st.success("⚖️ 결과와 효용을 고려하는 경향이 있습니다.")
    if "칸트" in counter:
        st.success("📜 규칙과 책임을 중요하게 생각합니다.")

    st.info("이 교구는 사회문화와 생활과 윤리 교과 개념을 밸런스 게임 형식으로 학습하기 위해 제작되었습니다.")
    
    # 🔗 이 부분이 새로 추가된 네이버 폼 연결 버튼입니다!
    st.divider()
    st.subheader("✍️ 게임을 마친 후 의견을 남겨주세요!")
    st.link_button("📋 네이버 폼 설문조사 참여하기", "https://naver.me/54K5u6na", use_container_width=True)
