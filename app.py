import streamlit as st
import pandas as pd
from datetime import datetime
import os

FILE_NAME = "weight_log.csv"

st.title("体重管理アプリ")

# CSV初期化
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["date", "time_type", "weight"])
    df.to_csv(FILE_NAME, index=False)

df = pd.read_csv(FILE_NAME)

# 入力
weight = st.number_input("体重(kg)", min_value=0.0, step=0.1)
time_type = st.selectbox("時間帯", ["morning", "night"])

if st.button("記録"):
    new = pd.DataFrame([{
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "time_type": time_type,
        "weight": weight
    }])
    df = pd.concat([df, new], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    st.success("保存しました")

# 表示
st.line_chart(df["weight"])
