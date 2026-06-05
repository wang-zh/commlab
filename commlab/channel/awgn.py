"""AWGN 信道。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from commlab.channel.base import Channel


class AWGNChannel(Channel):
    """根据信号平均功率添加高斯白噪声。"""

    def transmit(
        self,
        x: NDArray[np.floating] | NDArray[np.complexfloating],
        snr_db: float,
        seed: int | None = None,
    ) -> NDArray[np.floating] | NDArray[np.complexfloating]:
        signal = np.asarray(x)
        if signal.ndim != 1:
            raise ValueError("x 必须是一维数组")
        if signal.size == 0:
            raise ValueError("x 不能为空")
        if not np.isfinite(snr_db):
            raise ValueError("snr_db 必须是有限数")

        signal_power = float(np.mean(np.abs(signal) ** 2))
        snr_linear = 10 ** (snr_db / 10)
        noise_power = signal_power / snr_linear
        rng = np.random.default_rng(seed)

        if np.iscomplexobj(signal):
            std = np.sqrt(noise_power / 2)
            noise = rng.normal(0.0, std, size=signal.shape) + 1j * rng.normal(
                0.0,
                std,
                size=signal.shape,
            )
            return signal + noise

        std = np.sqrt(noise_power)
        noise = rng.normal(0.0, std, size=signal.shape)
        return signal + noise
