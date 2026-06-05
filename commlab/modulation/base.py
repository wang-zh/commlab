"""调制器抽象接口。"""

from __future__ import annotations

from abc import ABC, abstractmethod

import numpy as np
from numpy.typing import NDArray


class Modulator(ABC):
    """数字调制器基类。"""

    @property
    @abstractmethod
    def bits_per_symbol(self) -> int:
        """每个符号承载的 bit 数。"""

    @abstractmethod
    def modulate(self, bits: NDArray[np.integer]) -> NDArray[np.complex128]:
        """把 0/1 bit 序列映射为复数星座符号。"""

    @abstractmethod
    def demodulate(self, symbols: NDArray[np.complexfloating]) -> NDArray[np.uint8]:
        """对接收符号做 hard decision，返回 0/1 bit 序列。"""


def validate_binary_bits(bits: NDArray[np.integer]) -> NDArray[np.uint8]:
    """校验并返回一维 0/1 bit 数组。"""

    bit_array = np.asarray(bits)
    if bit_array.ndim != 1:
        raise ValueError("bits 必须是一维数组")
    if bit_array.size == 0:
        raise ValueError("bits 不能为空")
    if not np.all((bit_array == 0) | (bit_array == 1)):
        raise ValueError("bits 只能包含 0 和 1")
    return bit_array.astype(np.uint8, copy=False)
