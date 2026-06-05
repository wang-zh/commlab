"""SER 指标。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def symbol_error_rate(
    tx_symbols: NDArray[np.number],
    rx_symbols: NDArray[np.number],
) -> float:
    """计算离散符号判决或符号标签之间的误符号率。"""

    tx = np.asarray(tx_symbols)
    rx = np.asarray(rx_symbols)
    if tx.ndim != 1 or rx.ndim != 1:
        raise ValueError("tx_symbols 和 rx_symbols 必须是一维数组")
    if tx.shape != rx.shape:
        raise ValueError("tx_symbols 和 rx_symbols 长度必须一致")
    if tx.size == 0:
        raise ValueError("tx_symbols 和 rx_symbols 不能为空")
    return float(np.mean(tx != rx))
