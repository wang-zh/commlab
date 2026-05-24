from __future__ import annotations

import numpy as np
import pytest

from commlab.modulation import BPSKModulator, QPSKModulator


def test_bpsk_modulate_uses_expected_mapping() -> None:
    modulator = BPSKModulator()

    symbols = modulator.modulate(np.array([0, 1, 1, 0]))

    np.testing.assert_array_equal(symbols, np.array([-1, 1, 1, -1], dtype=np.complex128))


def test_bpsk_demodulate_restores_random_bits_without_noise() -> None:
    rng = np.random.default_rng(20260524)
    bits = rng.integers(0, 2, size=257)
    modulator = BPSKModulator()

    recovered = modulator.demodulate(modulator.modulate(bits))

    np.testing.assert_array_equal(recovered, bits)


def test_bpsk_rejects_non_binary_bits() -> None:
    modulator = BPSKModulator()

    with pytest.raises(ValueError, match="bits"):
        modulator.modulate(np.array([0, 1, 2]))


def test_qpsk_uses_gray_mapping_and_unit_average_energy() -> None:
    modulator = QPSKModulator()
    bits = np.array([0, 0, 0, 1, 1, 1, 1, 0])

    symbols = modulator.modulate(bits)

    expected = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) / np.sqrt(2)
    np.testing.assert_allclose(symbols, expected)
    assert np.mean(np.abs(symbols) ** 2) == pytest.approx(1.0)


def test_qpsk_demodulate_restores_random_bits_without_noise() -> None:
    rng = np.random.default_rng(20260524)
    bits = rng.integers(0, 2, size=258)
    modulator = QPSKModulator()

    recovered = modulator.demodulate(modulator.modulate(bits))

    np.testing.assert_array_equal(recovered, bits)


def test_qpsk_rejects_odd_number_of_bits() -> None:
    modulator = QPSKModulator()

    with pytest.raises(ValueError, match="2"):
        modulator.modulate(np.array([0, 1, 0]))
