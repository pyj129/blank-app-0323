import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="수열 학습", layout="wide")

st.title("📊 수열 단원 학습 도구")
st.markdown("등차수열과 등비수열을 자동으로 계산하고 시각화해보세요!")

# 사이드바에서 수열 종류 선택
st.sidebar.header("⚙️ 설정")
sequence_type = st.sidebar.radio("수열 종류를 선택하세요:", ["등차수열", "등비수열"])

# 슬라이더로 파라미터 설정
st.sidebar.subheader("수열의 파라미터")

a1 = st.sidebar.slider("첫째항 (a₁)", min_value=-100, max_value=100, value=1, step=1)

if sequence_type == "등차수열":
    d = st.sidebar.slider("공차 (d)", min_value=-50, max_value=50, value=1, step=1)
    r = None
else:  # 등비수열
    r = st.sidebar.slider("공비 (r)", min_value=-10.0, max_value=10.0, value=2.0, step=0.5)
    d = None

n = st.sidebar.slider("항의 개수 (n)", min_value=1, max_value=50, value=10, step=1)

# 수열 계산 함수
def calculate_sequence(a1, d=None, r=None, n=None):
    """수열 계산"""
    sequence = []
    if d is not None:  # 등차수열
        for i in range(n):
            sequence.append(a1 + i * d)
    else:  # 등비수열
        for i in range(n):
            sequence.append(a1 * (r ** i))
    return sequence

def calculate_sum(sequence, seq_type, a1, d=None, r=None):
    """수열의 합 계산"""
    if seq_type == "등차수열":
        # Sn = n/2 * (2a1 + (n-1)d) = n/2 * (a1 + an)
        n = len(sequence)
        sn = n * (sequence[0] + sequence[-1]) / 2
    else:  # 등비수열
        n = len(sequence)
        if r == 1:
            sn = a1 * n
        else:
            sn = a1 * (1 - r**n) / (1 - r)
    return sn

# 수열 생성
sequence = calculate_sequence(a1, d, r, n)
sn = calculate_sum(sequence, sequence_type, a1, d, r)

# 메인 콘텐츠를 탭으로 구성
tab1, tab2, tab3, tab4 = st.tabs(["📐 개념", "📈 그래프", "📋 데이터", "🎯 퀴즈"])

with tab1:
    st.subheader(f"🎓 {sequence_type} 학습")
    
    if sequence_type == "등차수열":
        st.markdown(f"""
        ### 등차수열의 정의
        연속된 두 항의 차가 **일정한 상수**인 수열입니다.
        
        **일반항:** 
        $$a_n = a_1 + (n-1)d$$
        
        **현재 설정:**
        - 첫째항: $a_1 = {a1}$
        - 공차: $d = {d}$
        
        **현재 등차수열의 일반항:**
        $$a_n = {a1} + (n-1) \\times {d}$$
        
        **수열의 합:**
        $$S_n = \\frac{{n}}{{2}}(2a_1 + (n-1)d) = \\frac{{n}}{{2}}(a_1 + a_n)$$
        $$S_{{{n}}} = {sn:.0f}$$
        
        ### 학습 포인트
        - 공차 $d > 0$ 이면 증가수열, $d < 0$ 이면 감소수열입니다.
        - 첫째항과 공차만 알면 어떤 항이든 구할 수 있습니다.
        - 등차수열의 합은 첫째항과 마지막 항의 평균에 항의 개수를 곱한 것입니다.
        """)
    else:
        st.markdown(f"""
        ### 등비수열의 정의
        연속된 두 항의 비가 **일정한 상수**인 수열입니다.
        
        **일반항:** 
        $$a_n = a_1 \\times r^{{n-1}}$$
        
        **현재 설정:**
        - 첫째항: $a_1 = {a1}$
        - 공비: $r = {r}$
        
        **현재 등비수열의 일반항:**
        $$a_n = {a1} \\times {r}^{{n-1}}$$
        
        **수열의 합:**
        """)
        if r == 1:
            st.markdown(f"$$S_n = n \\times a_1 = {n} \\times {a1} = {sn:.0f}$$")
        else:
            st.markdown(f"""
            $$S_n = a_1 \\times \\frac{{1-r^n}}{{1-r}} = {sn:.4f}$$
            """)
        
        st.markdown("""
        ### 학습 포인트
        - 공비 $|r| > 1$ 이면 수열이 빠르게 변합니다.
        - 공비 $0 < |r| < 1$ 이면 항들이 0에 가까워집니다.
        - 공비가 음수이면 항들의 부호가 번갈아 바뀝니다.
        """)

with tab2:
    st.subheader("📊 수열의 그래프")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = list(range(1, n + 1))
    y = sequence
    
    # 그래프 그리기
    ax.plot(x, y, marker='o', markersize=8, linewidth=2, label=sequence_type, color='#1f77b4')
    ax.scatter(x, y, s=100, color='#1f77b4', alpha=0.6, zorder=5)
    
    # 축 레이블 및 제목
    ax.set_xlabel('항 (n)', fontsize=12)
    ax.set_ylabel('값 ($a_n$)', fontsize=12)
    ax.set_title(f'{sequence_type} 그래프', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=10)
    
    # x축을 정수로만 표시
    ax.set_xticks(x)
    
    st.pyplot(fig)

with tab3:
    st.subheader("📋 수열 데이터")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 수열의 항들")
        data_list = []
        for i, seq_val in enumerate(sequence):
            if isinstance(seq_val, float):
                data_list.append(f"$a_{{{i+1}}}$ = {seq_val:.2f}")
            else:
                data_list.append(f"$a_{{{i+1}}}$ = {seq_val}")
        st.write(" | ".join(data_list))
    
    with col2:
        st.markdown("### 통계")
        st.metric("수열의 합 ($S_n$)", f"{sn:.2f}" if isinstance(sn, float) else sn)
        st.metric("첫째항", a1)
        last_term = sequence[-1]
        st.metric("마지막항", f"{last_term:.2f}" if isinstance(last_term, float) else last_term)
        if sequence_type == "등차수열":
            st.metric("공차 (d)", d)
        else:
            st.metric("공비 (r)", r)

with tab4:
    st.subheader("🎯 퀴즈: 다음 항 맞추기")
    
    # 퀴즈 문제 설정
    st.markdown(f"""
    **문제:** 다음 {sequence_type}에서 {n+1}번째 항은 무엇일까요?
    """)
    
    # 현재까지의 수열 표시
    display_seq = []
    for i, val in enumerate(sequence[:min(5, len(sequence))]):
        if isinstance(val, float):
            display_seq.append(f"{val:.2f}")
        else:
            display_seq.append(str(val))
    if len(sequence) > 5:
        display_seq.append("...")
    
    st.write("**주어진 수열:**", " , ".join(display_seq))
    
    # 다음 항 계산
    if sequence_type == "등차수열":
        next_term = a1 + n * d
    else:
        next_term = a1 * (r ** n)
    
    # 정답 보기 버튼
    if st.button("정답 보기", key="answer_button"):
        if isinstance(next_term, float):
            st.success(f"✅ 정답: $a_{{{n+1}}} = {next_term:.2f}$")
        else:
            st.success(f"✅ 정답: $a_{{{n+1}}} = {next_term}$")
        
        # 풀이 설명
        if sequence_type == "등차수열":
            st.markdown(f"""
            **풀이:**
            $$a_{{{n+1}}} = a_1 + n \\times d = {a1} + {n} \\times {d} = {next_term}$$
            """)
        else:
            st.markdown(f"""
            **풀이:**
            $$a_{{{n+1}}} = a_1 \\times r^{{{n}}} = {a1} \\times {r}^{{{n}}} = {next_term:.2f}$$
            """)
    
    st.divider()
    st.markdown("**💡 팁:** 버튼을 클릭하면 정답과 자세한 풀이가 나타납니다!")

st.markdown("---")
st.markdown("""\n**💡 사용 가이드:**
- 👈 왼쪽 사이드바에서 수열 종류와 파라미터를 조절하세요
- 📐 개념 탭에서 수열의 정의와 공식을 배울 수 있습니다
- 📈 그래프 탭에서 수열을 시각화된 그래프로 볼 수 있습니다
- 📋 데이터 탭에서 계산된 수열의 값들과 합을 확인할 수 있습니다
- 🎯 퀴즈 탭에서 다음 항을 맞춰보세요!
""")
