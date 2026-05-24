"""QPSK 调制与解调。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from commlab.modulation.base import Modulator, validate_binary_bits


class QPSKModulator(Modulator):
    """使用 Gray mapping 的 QPSK 调制器，平均符号能量归一化为 1。"""

    @property
    def bits_per_symbol(self) -> int:
        return 2

    def modulate(self, bits: NDArray[np.integer]) -> NDArray[np.complex128]:
        bit_array = validate_binary_bits(bits)
        if bit_array.size % self.bits_per_symbol != 0:
            raise ValueError("QPSK 输入 bits 数量必须是 2 的倍数")

        bit_pairs = bit_array.reshape(-1, self.bits_per_symbol)
        real = np.where(bit_pairs[:, 1] == 0, 1.0, -1.0)
        imag = np.where(bit_pairs[:, 0] == 0, 1.0, -1.0)
        return ((real + 1j * imag) / np.sqrt(2)).astype(np.complex128)

    def demodulate(self, symbols: NDArray[np.complexfloating]) -> NDArray[np.uint8]:
        symbol_array = np.asarray(symbols)
        bits = np.empty(symbol_array.size * self.bits_per_symbol, dtype=np.uint8)
        bits[0::2] = np.imag(symbol_array) < 0
        bits[1::2] = np.real(symbol_array) < 0
        return bits
