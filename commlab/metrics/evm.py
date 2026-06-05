"""EVM 指标。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def evm_rms(
    reference: NDArray[np.number],
    measured: NDArray[np.number],
) -> float:
    """计算 measured 相对 reference 的 RMS EVM。"""

    ref = np.asarray(reference)
    meas = np.asarray(measured)
    if ref.ndim != 1 or meas.ndim != 1:
        raise ValueError("reference 和 measured 必须是一维数组")
    if ref.shape != meas.shape:
        raise ValueError("reference 和 measured 长度必须一致")
    if ref.size == 0:
        raise ValueError("reference 和 measured 不能为空")

    reference_power = float(np.mean(np.abs(ref) ** 2))
    if reference_power == 0:
        raise ValueError("reference 平均功率不能为 0")

    error_power = float(np.mean(np.abs(meas - ref) ** 2))
    return float(np.sqrt(error_power / reference_power))
