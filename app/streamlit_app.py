"""CommLab Lite 的 Streamlit 演示入口。"""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

import numpy as np
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from commlab.simulation import simulate_ber_curve, simulate_digital_link  # noqa: E402
from commlab.visualization import plot_ber_curve, plot_constellation, plot_waveform  # noqa: E402


def _curve_to_csv(snr_db_list: list[float], ber_list: list[float]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["snr_db", "ber"])
    writer.writerows(zip(snr_db_list, ber_list, strict=True))
    return output.getvalue()


def main() -> None:
    st.set_page_config(page_title="CommLab Lite", page_icon="CL", layout="wide")

    st.title("CommLab Lite：数字调制与 AWGN 信道可视化")

    st.sidebar.header("仿真参数")
    modulation = st.sidebar.selectbox("调制方式", ["BPSK", "QPSK", "16QAM"], index=1)
    channel = st.sidebar.selectbox("信道类型", ["AWGN"])
    snr_db = st.sidebar.slider("SNR (dB)", min_value=-5, max_value=30, value=10, step=1)
    num_bits = st.sidebar.number_input(
        "bit 数",
        min_value=200,
        max_value=100_000,
        value=10_000,
        step=200,
    )
    seed = st.sidebar.number_input("随机种子", min_value=0, max_value=99_999_999, value=20260524)
    ber_curve_snr_min = st.sidebar.number_input("BER 曲线最小 SNR", value=-4, step=1)
    ber_curve_snr_max = st.sidebar.number_input("BER 曲线最大 SNR", value=14, step=1)
    ber_curve_points = st.sidebar.number_input("BER 曲线点数", min_value=2, max_value=30, value=10)
    run_simulation = st.sidebar.button("Run Simulation", type="primary")

    if ber_curve_snr_min >= ber_curve_snr_max:
        st.error("BER 曲线最大 SNR 必须大于最小 SNR")
        return

    current_params = (
        modulation,
        channel,
        snr_db,
        int(num_bits),
        int(seed),
        float(ber_curve_snr_min),
        float(ber_curve_snr_max),
        int(ber_curve_points),
    )
    should_run = (
        run_simulation
        or "result" not in st.session_state
        or "curve" not in st.session_state
        or st.session_state.get("params") != current_params
    )
    if should_run:
        snr_points = [
            float(value)
            for value in np.linspace(
                float(ber_curve_snr_min),
                float(ber_curve_snr_max),
                int(ber_curve_points),
            )
        ]
        try:
            with st.spinner("运行仿真中..."):
                st.session_state.result = simulate_digital_link(
                    modulation=modulation,
                    channel=channel,
                    snr_db=snr_db,
                    num_bits=int(num_bits),
                    seed=int(seed),
                )
                st.session_state.curve = simulate_ber_curve(
                    modulation=modulation,
                    channel=channel,
                    snr_db_list=snr_points,
                    num_bits=min(int(num_bits), 20_000),
                    seed=int(seed),
                )
                st.session_state.params = current_params
        except ValueError as exc:
            st.error(str(exc))
            return

    result = st.session_state.result
    curve = st.session_state.curve
    metadata = result["metadata"]

    st.subheader("参数摘要")
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("调制方式", modulation)
    col2.metric("信道类型", channel)
    col3.metric("SNR", f"{snr_db} dB")
    col4.metric("发送 bits", f"{metadata['num_bits']}")
    col5.metric("seed", f"{metadata['seed']}")

    metric_left, metric_right = st.columns(2)
    metric_left.metric("BER", f"{result['ber']:.3e}")
    metric_right.metric("EVM", f"{result['evm']:.3e}")

    constellation_col, curve_col = st.columns(2)
    with constellation_col:
        st.plotly_chart(
            plot_constellation(result["rx_symbols"], title=f"{modulation} 接收星座图"),
            use_container_width=True,
        )
    with curve_col:
        st.plotly_chart(
            plot_ber_curve(
                curve["snr_db_list"],
                curve["ber_list"],
                title=f"{modulation} BER vs SNR",
            ),
            use_container_width=True,
        )

    st.plotly_chart(
        plot_waveform(
            result["rx_symbols"][: min(200, result["rx_symbols"].size)], title="接收信号波形"
        ),
        use_container_width=True,
    )

    st.markdown("当前链路使用 hard decision 解调；AWGN 下 EVM 直接由接收符号相对发送符号计算。")

    st.download_button(
        "导出 BER 曲线 CSV",
        data=_curve_to_csv(curve["snr_db_list"], curve["ber_list"]),
        file_name="ber_curve_awgn.csv",
        mime="text/csv",
    )

    with st.expander("核心调用代码", expanded=False):
        st.code(
            f"""from commlab.simulation import simulate_ber_curve, simulate_digital_link

result = simulate_digital_link(
    modulation="{modulation}",
    channel="{channel}",
    snr_db={snr_db},
    num_bits={int(num_bits)},
    seed={int(seed)},
)
print(result["ber"], result["evm"])

curve = simulate_ber_curve(
    modulation="{modulation}",
    channel="{channel}",
    snr_db_list={curve["snr_db_list"]},
    num_bits={min(int(num_bits), 20_000)},
    seed={int(seed)},
)""",
            language="python",
        )


if __name__ == "__main__":
    main()
