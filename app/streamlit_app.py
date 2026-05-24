"""CommLab Lite 的最小 Streamlit 入口。"""

from __future__ import annotations

import streamlit as st


def main() -> None:
    st.set_page_config(page_title="CommLab Lite", page_icon="CL", layout="wide")

    st.title("CommLab Lite")
    st.caption("交互式通信算法实验室")

    st.sidebar.header("仿真参数")
    modulation = st.sidebar.selectbox("调制方式", ["BPSK", "QPSK", "16QAM"])
    channel = st.sidebar.selectbox("信道类型", ["AWGN", "Rayleigh"])
    snr_db = st.sidebar.slider("SNR (dB)", min_value=-5, max_value=30, value=10, step=1)
    num_symbols = st.sidebar.number_input(
        "符号数",
        min_value=128,
        max_value=100_000,
        value=2_000,
        step=128,
    )

    st.subheader("本地 Demo 骨架")
    st.write(
        "CommLab 已经准备好接入第一批算法模块。"
        "下一步会加入 BPSK/QPSK 调制实现和对应测试。"
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("调制方式", modulation)
    col2.metric("信道类型", channel)
    col3.metric("SNR", f"{snr_db} dB")
    col4.metric("符号数", f"{num_symbols:,}")

    st.info(
        "这个页面目前只保留项目骨架所需的最小内容。"
        "核心 package 实现后，仿真结果会在这里展示。"
    )


if __name__ == "__main__":
    main()
