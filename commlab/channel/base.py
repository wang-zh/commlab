"""信道模型抽象接口。"""

from __future__ import annotations

from abc import ABC, abstractmethod

import numpy as np
from numpy.typing import NDArray


class Channel(ABC):
    """通信信道基类。"""

    @abstractmethod
    def transmit(
        self,
        x: NDArray[np.floating] | NDArray[np.complexfloating],
        snr_db: float,
        seed: int | None = None,
    ) -> NDArray[np.floating] | NDArray[np.complexfloating]:
        """在指定 SNR 下传输输入信号。"""
