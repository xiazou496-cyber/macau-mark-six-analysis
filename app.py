
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="澳门六合彩数据分析",
    page_icon="📊",
    layout="wide"
)

st.title("📊 澳门六合彩数据分析系统")
st.write("欢迎使用历史开奖记录分析平台")

url = "https://raw.githubusercontent.com/marksixdata/marksix-draws-dataset/main/data/macau.csv"

try:
    df = pd.read_csv(url)

    st.success("历史数据读取成功！")

    st.metric("历史记录总数", len(df))

    st.subheader("历史开奖记录")
    st.dataframe(df, use_container_width=True)

    st.subheader("数据字段")
    st.write(list(df.columns))

except Exception as e:
    st.error("数据读取失败")
    st.write(str(e))
