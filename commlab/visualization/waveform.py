"""波形可视化。"""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
from numpy.typing import NDArray


def plot_waveform(
    x: NDArray[np.number],
    title: str = "Waveform",
) -> go.Figure:
    """绘制一维信号的时域波形。"""

    signal = np.asarray(x)
    if signal.ndim != 1:
        raise ValueError("x 必须是一维数组")
    if signal.size == 0:
        raise ValueError("x 不能为空")

    sample_index = np.arange(signal.size)
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=sample_index,
            y=np.real(signal),
            mode="lines",
            name="Real",
        )
    )
    if np.iscomplexobj(signal):
        figure.add_trace(
            go.Scatter(
                x=sample_index,
                y=np.imag(signal),
                mode="lines",
                name="Imaginary",
            )
        )
    figure.update_layout(
        title=title,
        xaxis_title="Sample",
        yaxis_title="Amplitude",
        template="plotly_white",
    )
    return figure
