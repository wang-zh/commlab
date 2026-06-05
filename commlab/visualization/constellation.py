"""星座图可视化。"""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
from numpy.typing import NDArray


def plot_constellation(
    symbols: NDArray[np.complexfloating],
    title: str = "星座图",
) -> go.Figure:
    """绘制复数符号的星座图。"""

    symbol_array = np.asarray(symbols)
    if symbol_array.size == 0:
        raise ValueError("symbols 不能为空")

    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=np.real(symbol_array),
            y=np.imag(symbol_array),
            mode="markers",
            name="接收符号",
            marker={"size": 6, "opacity": 0.65},
        )
    )
    figure.update_layout(
        title=title,
        xaxis_title="同相分量 I",
        yaxis_title="正交分量 Q",
        template="plotly_white",
        showlegend=False,
    )
    figure.update_yaxes(scaleanchor="x", scaleratio=1)
    return figure
