"""16QAM 调制与解调。"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from commlab.modulation.base import Modulator, validate_binary_bits


class QAM16Modulator(Modulator):
    """方形 16QAM 调制器，I/Q 两路使用 4-PAM Gray mapping。"""

    _LEVELS = np.array([-3.0, -1.0, 1.0, 3.0])
    _BITS = np.array(
        [
            [0, 0],
            [0, 1],
            [1, 1],
            [1, 0],
        ],
        dtype=np.uint8,
    )

    @property
    def bits_per_symbol(self) -> int:
        return 4

    def modulate(self, bits: NDArray[np.integer]) -> NDArray[np.complex128]:
        bit_array = validate_binary_bits(bits)
        if bit_array.size % self.bits_per_symbol != 0:
            raise ValueError("16QAM 输入 bits 数量必须是 4 的倍数")

        groups = bit_array.reshape(-1, self.bits_per_symbol)
        i_levels = self._map_pam_bits_to_levels(groups[:, 0:2])
        q_levels = self._map_pam_bits_to_levels(groups[:, 2:4])
        return ((i_levels + 1j * q_levels) / np.sqrt(10)).astype(np.complex128)

    def demodulate(self, symbols: NDArray[np.complexfloating]) -> NDArray[np.uint8]:
        symbol_array = np.asarray(symbols)
        scaled = symbol_array * np.sqrt(10)
        i_bits = self._nearest_pam_bits(np.real(scaled))
        q_bits = self._nearest_pam_bits(np.imag(scaled))

        bits = np.empty(symbol_array.size * self.bits_per_symbol, dtype=np.uint8)
        bits.reshape(-1, self.bits_per_symbol)[:, 0:2] = i_bits
        bits.reshape(-1, self.bits_per_symbol)[:, 2:4] = q_bits
        return bits

    @classmethod
    def _map_pam_bits_to_levels(cls, bit_pairs: NDArray[np.uint8]) -> NDArray[np.float64]:
        indices = np.empty(bit_pairs.shape[0], dtype=np.intp)
        for index, bits in enumerate(cls._BITS):
            matches = np.all(bit_pairs == bits, axis=1)
            indices[matches] = index
        return cls._LEVELS[indices]

    @classmethod
    def _nearest_pam_bits(cls, values: NDArray[np.floating]) -> NDArray[np.uint8]:
        distances = np.abs(values[:, np.newaxis] - cls._LEVELS[np.newaxis, :])
        nearest = np.argmin(distances, axis=1)
        return cls._BITS[nearest]
