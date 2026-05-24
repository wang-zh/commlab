"""Minimal Streamlit entry point for CommLab Lite."""

from __future__ import annotations

import streamlit as st


def main() -> None:
    st.set_page_config(page_title="CommLab Lite", page_icon="CL", layout="wide")

    st.title("CommLab Lite")
    st.caption("Interactive Communication Algorithm Lab")

    st.sidebar.header("Simulation")
    modulation = st.sidebar.selectbox("Modulation", ["BPSK", "QPSK", "16QAM"])
    channel = st.sidebar.selectbox("Channel", ["AWGN", "Rayleigh"])
    snr_db = st.sidebar.slider("SNR (dB)", min_value=-5, max_value=30, value=10, step=1)
    num_symbols = st.sidebar.number_input(
        "Symbols",
        min_value=128,
        max_value=100_000,
        value=2_000,
        step=128,
    )

    st.subheader("Local Demo Shell")
    st.write(
        "CommLab is ready for the first algorithm modules. "
        "The next task will add BPSK/QPSK modulation and tests."
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Modulation", modulation)
    col2.metric("Channel", channel)
    col3.metric("SNR", f"{snr_db} dB")
    col4.metric("Symbols", f"{num_symbols:,}")

    st.info(
        "This page is intentionally minimal for the project scaffold. "
        "Simulation results will appear here after the core package is implemented."
    )


if __name__ == "__main__":
    main()
