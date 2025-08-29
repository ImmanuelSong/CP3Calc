import streamlit as st

st.title("🧮 간단 계산기 (Streamlit)")

num1 = st.number_input("첫 번째 숫자를 입력하세요:", value=0.0, format="%.2f")
num2 = st.number_input("두 번째 숫자를 입력하세요:", value=0.0, format="%.2f")

operation = st.selectbox("연산을 선택하세요:", ["더하기 (+)", "빼기 (-)", "곱하기 (×)", "나누기 (÷)"])

if st.button("계산하기"):
    if operation == "더하기 (+)":
        result = num1 + num2
    elif operation == "빼기 (-)":
        result = num1 - num2
    elif operation == "곱하기 (×)":
        result = num1 * num2
    elif operation == "나누기 (÷)":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "0으로 나눌 수 없습니다!"
    st.success(f"결과: {result}")
