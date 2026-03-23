import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="수열 학습", layout="wide")

st.title("📊 수열 단원 학습 도구 - 수열 비교")
st.markdown("두 개의 등차수열과 등비수열을 자동으로 계산하고 비교 시각화해보세요!")

# 사이드바에서 설정
st.sidebar.header("⚙️ 설정")
st.sidebar.subheader("📋 항의 개수")
n = st.sidebar.number_input("항의 개수 (n)", min_value=1, max_value=50, value=10, step=1)

# 수열 1 설정
st.sidebar.subheader("🔵 수열 1의 파라미터")
seq1_type = st.sidebar.radio("수열 1의 종류:", ["등차수열", "등비수열"], key="seq1_type")

a1_1 = st.sidebar.number_input("첫째항 (a₁)", min_value=-100, max_value=100, value=1, step=1, key="a1_1")

if seq1_type == "등차수열":
    d1 = st.sidebar.number_input("공차 (d)", min_value=-50, max_value=50, value=1, step=1, key="d1")
    r1 = None
else:
    r1 = st.sidebar.number_input("공비 (r)", min_value=-10.0, max_value=10.0, value=2.0, step=0.5, key="r1")
    d1 = None

# 수열 2 설정
st.sidebar.subheader("🟠 수열 2의 파라미터")
seq2_type = st.sidebar.radio("수열 2의 종류:", ["등차수열", "등비수열"], key="seq2_type")

a1_2 = st.sidebar.number_input("첫째항 (a₁)", min_value=-100, max_value=100, value=2, step=1, key="a1_2")

if seq2_type == "등차수열":
    d2 = st.sidebar.number_input("공차 (d)", min_value=-50, max_value=50, value=2, step=1, key="d2")
    r2 = None
else:
    r2 = st.sidebar.number_input("공비 (r)", min_value=-10.0, max_value=10.0, value=1.5, step=0.5, key="r2")
    d2 = None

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
        n = len(sequence)
        sn = n * (sequence[0] + sequence[-1]) / 2
    else:  # 등비수열
        n = len(sequence)
        if r == 1:
            sn = a1 * n
        else:
            sn = a1 * (1 - r**n) / (1 - r)
    return sn

# 두 수열 생성
sequence1 = calculate_sequence(a1_1, d1, r1, n)
sn1 = calculate_sum(sequence1, seq1_type, a1_1, d1, r1)

sequence2 = calculate_sequence(a1_2, d2, r2, n)
sn2 = calculate_sum(sequence2, seq2_type, a1_2, d2, r2)

# 메인 콘텐츠를 탭으로 구성
tab1, tab2, tab3, tab4 = st.tabs(["📐 개념", "📈 비교 그래프", "📋 데이터", "🎯 퀴즈"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔵 수열 1")
        if seq1_type == "등차수열":
            st.markdown(f"""
            ### 등차수열
            
            **일반항:** 
            $$a_n = a_1 + (n-1)d$$
            
            **파라미터:**
            - 첫째항: $a_1 = {a1_1}$
            - 공차: $d = {d1}$
            
            **일반항 공식:**
            $$a_n = {a1_1} + (n-1) \\times {d1}$$
            
            **합:** $S_{{{n}}} = {sn1:.2f}$
            """)
        else:
            st.markdown(f"""
            ### 등비수열
            
            **일반항:** 
            $$a_n = a_1 \\times r^{{n-1}}$$
            
            **파라미터:**
            - 첫째항: $a_1 = {a1_1}$
            - 공비: $r = {r1}$
            
            **일반항 공식:**
            $$a_n = {a1_1} \\times {r1}^{{n-1}}$$
            
            **합:** $S_{{{n}}} = {sn1:.4f}$
            """)
    
    with col2:
        st.subheader("🟠 수열 2")
        if seq2_type == "등차수열":
            st.markdown(f"""
            ### 등차수열
            
            **일반항:** 
            $$a_n = a_1 + (n-1)d$$
            
            **파라미터:**
            - 첫째항: $a_1 = {a1_2}$
            - 공차: $d = {d2}$
            
            **일반항 공식:**
            $$a_n = {a1_2} + (n-1) \\times {d2}$$
            
            **합:** $S_{{{n}}} = {sn2:.2f}$
            """)
        else:
            st.markdown(f"""
            ### 등비수열
            
            **일반항:** 
            $$a_n = a_1 \\times r^{{n-1}}$$
            
            **파라미터:**
            - 첫째항: $a_1 = {a1_2}$
            - 공비: $r = {r2}$
            
            **일반항 공식:**
            $$a_n = {a1_2} \\times {r2}^{{n-1}}$$
            
            **합:** $S_{{{n}}} = {sn2:.4f}$
            """)

with tab2:
    st.subheader("📈 두 수열의 비교 그래프")
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    x = list(range(1, n + 1))
    
    # 수열 1 그래프
    axes[0].plot(x, sequence1, marker='o', markersize=8, linewidth=2, label=seq1_type, color='#1f77b4')
    axes[0].scatter(x, sequence1, s=100, color='#1f77b4', alpha=0.6, zorder=5)
    axes[0].set_xlabel('항 (n)', fontsize=11)
    axes[0].set_ylabel('값 ($a_n$)', fontsize=11)
    axes[0].set_title(f'🔵 수열 1: {seq1_type}', fontsize=12, fontweight='bold')
    axes[0].grid(True, alpha=0.3)
    axes[0].set_xticks(x)
    axes[0].legend(fontsize=9)
    
    # 수열 2 그래프
    axes[1].plot(x, sequence2, marker='s', markersize=8, linewidth=2, label=seq2_type, color='#ff7f0e')
    axes[1].scatter(x, sequence2, s=100, color='#ff7f0e', alpha=0.6, zorder=5)
    axes[1].set_xlabel('항 (n)', fontsize=11)
    axes[1].set_ylabel('값 ($a_n$)', fontsize=11)
    axes[1].set_title(f'🟠 수열 2: {seq2_type}', fontsize=12, fontweight='bold')
    axes[1].grid(True, alpha=0.3)
    axes[1].set_xticks(x)
    axes[1].legend(fontsize=9)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # 통합 비교 그래프
    st.subheader("📊 통합 비교 그래프")
    fig_compare, ax_compare = plt.subplots(figsize=(12, 6))
    
    ax_compare.plot(x, sequence1, marker='o', markersize=8, linewidth=2.5, label=f'수열 1 ({seq1_type})', color='#1f77b4')
    ax_compare.plot(x, sequence2, marker='s', markersize=8, linewidth=2.5, label=f'수열 2 ({seq2_type})', color='#ff7f0e')
    ax_compare.scatter(x, sequence1, s=100, color='#1f77b4', alpha=0.6, zorder=5)
    ax_compare.scatter(x, sequence2, s=100, color='#ff7f0e', alpha=0.6, zorder=5)
    
    ax_compare.set_xlabel('항 (n)', fontsize=12)
    ax_compare.set_ylabel('값 ($a_n$)', fontsize=12)
    ax_compare.set_title('두 수열의 비교', fontsize=14, fontweight='bold')
    ax_compare.grid(True, alpha=0.3)
    ax_compare.legend(fontsize=11, loc='best')
    ax_compare.set_xticks(x)
    
    st.pyplot(fig_compare)

with tab3:
    st.subheader("📋 수열 데이터 비교")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔵 수열 1의 항들")
        data_list1 = []
        for i, val in enumerate(sequence1):
            if isinstance(val, float):
                data_list1.append(f"$a_{{{i+1}}}$ = {val:.2f}")
            else:
                data_list1.append(f"$a_{{{i+1}}}$ = {int(val)}")
        st.write(" | ".join(data_list1))
        
        st.markdown("##### 통계")
        col_s1, col_s2 = st.columns(2)
        with col_s1:
            st.metric("수열의 합", f"{sn1:.2f}" if isinstance(sn1, float) else int(sn1))
            st.metric("첫째항", a1_1)
        with col_s2:
            last1 = sequence1[-1]
            st.metric("마지막항", f"{last1:.2f}" if isinstance(last1, float) else int(last1))
            if seq1_type == "등차수열":
                st.metric("공차 (d)", d1)
            else:
                st.metric("공비 (r)", r1)
    
    with col2:
        st.markdown("### 🟠 수열 2의 항들")
        data_list2 = []
        for i, val in enumerate(sequence2):
            if isinstance(val, float):
                data_list2.append(f"$a_{{{i+1}}}$ = {val:.2f}")
            else:
                data_list2.append(f"$a_{{{i+1}}}$ = {int(val)}")
        st.write(" | ".join(data_list2))
        
        st.markdown("##### 통계")
        col_s3, col_s4 = st.columns(2)
        with col_s3:
            st.metric("수열의 합", f"{sn2:.2f}" if isinstance(sn2, float) else int(sn2))
            st.metric("첫째항", a1_2)
        with col_s4:
            last2 = sequence2[-1]
            st.metric("마지막항", f"{last2:.2f}" if isinstance(last2, float) else int(last2))
            if seq2_type == "등차수열":
                st.metric("공차 (d)", d2)
            else:
                st.metric("공비 (r)", r2)
    
    # 비교 분석
    st.divider()
    st.subheader("🔍 수열 비교 분석")
    
    comparison_col1, comparison_col2, comparison_col3 = st.columns(3)
    
    with comparison_col1:
        st.markdown("**합 비교**")
        if sn1 > sn2:
            st.info(f"수열 1의 합이 더 큽니다\n({sn1:.2f} > {sn2:.2f})")
        elif sn1 < sn2:
            st.info(f"수열 2의 합이 더 큽니다\n({sn2:.2f} > {sn1:.2f})")
        else:
            st.info(f"두 수열의 합이 같습니다\n({sn1:.2f} = {sn2:.2f})")
    
    with comparison_col2:
        st.markdown("**마지막 항 비교**")
        if sequence1[-1] > sequence2[-1]:
            st.info(f"수열 1의 마지막 항이 더 큽니다\n({sequence1[-1]:.2f} > {sequence2[-1]:.2f})")
        elif sequence1[-1] < sequence2[-1]:
            st.info(f"수열 2의 마지막 항이 더 큽니다\n({sequence2[-1]:.2f} > {sequence1[-1]:.2f})")
        else:
            st.info(f"두 수열의 마지막 항이 같습니다")
    
    with comparison_col3:
        st.markdown("**수열 종류**")
        st.info(f"수열 1: {seq1_type}\n수열 2: {seq2_type}")

with tab4:
    st.subheader("🎯 퀴즈: 다음 항 맞추기")
    
    quiz_col1, quiz_col2 = st.columns(2)
    
    with quiz_col1:
        st.markdown("### 🔵 수열 1의 퀴즈")
        st.markdown(f"**문제:** {n+1}번째 항은 무엇일까요?")
        
        display_seq1 = []
        for i, val in enumerate(sequence1[:min(5, len(sequence1))]):
            if isinstance(val, float):
                display_seq1.append(f"{val:.2f}")
            else:
                display_seq1.append(str(int(val)))
        if len(sequence1) > 5:
            display_seq1.append("...")
        
        st.write("**주어진 수열:**", " , ".join(display_seq1))
        
        if seq1_type == "등차수열":
            next_term1 = a1_1 + n * d1
        else:
            next_term1 = a1_1 * (r1 ** n)
        
        if st.button("정답 보기", key="answer_button_1"):
            if isinstance(next_term1, float):
                st.success(f"✅ 정답: $a_{{{n+1}}} = {next_term1:.2f}$")
            else:
                st.success(f"✅ 정답: $a_{{{n+1}}} = {int(next_term1)}$")
            
            if seq1_type == "등차수열":
                st.markdown(f"""
                **풀이:**
                $$a_{{{n+1}}} = a_1 + n \\times d = {a1_1} + {n} \\times {d1} = {next_term1}$$
                """)
            else:
                st.markdown(f"""
                **풀이:**
                $$a_{{{n+1}}} = a_1 \\times r^{{{n}}} = {a1_1} \\times {r1}^{{{n}}} = {next_term1:.4f}$$
                """)
    
    with quiz_col2:
        st.markdown("### 🟠 수열 2의 퀴즈")
        st.markdown(f"**문제:** {n+1}번째 항은 무엇일까요?")
        
        display_seq2 = []
        for i, val in enumerate(sequence2[:min(5, len(sequence2))]):
            if isinstance(val, float):
                display_seq2.append(f"{val:.2f}")
            else:
                display_seq2.append(str(int(val)))
        if len(sequence2) > 5:
            display_seq2.append("...")
        
        st.write("**주어진 수열:**", " , ".join(display_seq2))
        
        if seq2_type == "등차수열":
            next_term2 = a1_2 + n * d2
        else:
            next_term2 = a1_2 * (r2 ** n)
        
        if st.button("정답 보기", key="answer_button_2"):
            if isinstance(next_term2, float):
                st.success(f"✅ 정답: $a_{{{n+1}}} = {next_term2:.2f}$")
            else:
                st.success(f"✅ 정답: $a_{{{n+1}}} = {int(next_term2)}$")
            
            if seq2_type == "등차수열":
                st.markdown(f"""
                **풀이:**
                $$a_{{{n+1}}} = a_1 + n \\times d = {a1_2} + {n} \\times {d2} = {next_term2}$$
                """)
            else:
                st.markdown(f"""
                **풀이:**
                $$a_{{{n+1}}} = a_1 \\times r^{{{n}}} = {a1_2} \\times {r2}^{{{n}}} = {next_term2:.4f}$$
                """)

st.markdown("---")
st.markdown("""
**💡 사용 가이드:**
- 👈 왼쪽 사이드바에서 두 수열의 종류와 파라미터를 조절하세요
- 📐 개념 탭에서 각 수열의 수학적 정의와 공식을 학습하세요
- 📈 비교 그래프 탭에서 두 수열을 시각적으로 비교하세요
- 📋 데이터 탭에서 각 항의 값과 통계를 확인하고 비교하세요
- 🎯 퀴즈 탭에서 다음 항을 예측해보세요!
""")
