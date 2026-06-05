"""BER 指标。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def bit_error_rate(tx_bits: NDArray[np.integer], rx_bits: NDArray[np.integer]) -> float:
    """计算发送 bit 和接收 bit 之间的误码率。"""

    tx = np.asarray(tx_bits)
    rx = np.asarray(rx_bits)
    if tx.ndim != 1 or rx.ndim != 1:
        raise ValueError("tx_bits 和 rx_bits 必须是一维数组")
    if tx.shape != rx.shape:
        raise ValueError("tx_bits 和 rx_bits 长度必须一致")
    if tx.size == 0:
        raise ValueError("tx_bits 和 rx_bits 不能为空")
    if not np.all((tx == 0) | (tx == 1)) or not np.all((rx == 0) | (rx == 1)):
        raise ValueError("tx_bits 和 rx_bits 只能包含 0 和 1")
    return float(np.mean(tx != rx))
