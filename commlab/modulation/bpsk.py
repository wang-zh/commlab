"""BPSK 调制与解调。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from commlab.modulation.base import Modulator, validate_binary_bits


class BPSKModulator(Modulator):
    """BPSK 调制器，映射关系为 0 -> -1，1 -> +1。"""

    @property
    def bits_per_symbol(self) -> int:
        return 1

    def modulate(self, bits: NDArray[np.integer]) -> NDArray[np.complex128]:
        bit_array = validate_binary_bits(bits)
        return (2 * bit_array.astype(np.float64) - 1).astype(np.complex128)

    def demodulate(self, symbols: NDArray[np.complexfloating]) -> NDArray[np.uint8]:
        symbol_array = np.asarray(symbols)
        return (np.real(symbol_array) >= 0).astype(np.uint8)
