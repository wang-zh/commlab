"""BER 曲线可视化。"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import plotly.graph_objects as go


def plot_ber_curve(
    snr_db_list: Sequence[float],
    ber_list: Sequence[float],
    title: str = "BER vs SNR",
) -> go.Figure:
    """绘制 BER 随 SNR 变化的曲线。"""

    snr_values = list(snr_db_list)
    ber_values = np.asarray(list(ber_list), dtype=np.float64)
    if not snr_values:
        raise ValueError("snr_db_list 不能为空")
    if ber_values.size == 0:
        raise ValueError("ber_list 不能为空")
    if len(snr_values) != ber_values.size:
        raise ValueError("snr_db_list 和 ber_list 长度必须一致")
    if np.any(ber_values < 0):
        raise ValueError("ber_list 不能包含负数")

    display_ber = np.where(ber_values == 0, 1e-12, ber_values)

    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=snr_values,
            y=display_ber.tolist(),
            mode="lines+markers",
            name="BER",
        )
    )
    figure.update_layout(
        title=title,
        xaxis_title="SNR (dB)",
        yaxis_title="BER",
        yaxis_type="log",
        template="plotly_white",
    )
    return figure
