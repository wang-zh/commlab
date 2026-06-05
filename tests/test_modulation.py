from __future__ import annotations

import numpy as np
import pytest

from commlab.modulation import BPSKModulator, Modulator, QAM16Modulator, QPSKModulator


def test_bpsk_modulate_uses_expected_mapping() -> None:
    modulator = BPSKModulator()

    symbols = modulator.modulate(np.array([0, 1, 1, 0]))

    assert isinstance(symbols, np.ndarray)
    assert np.issubdtype(symbols.dtype, np.number)
    np.testing.assert_array_equal(symbols, np.array([-1, 1, 1, -1]))


@pytest.mark.parametrize(
    ("modulator", "num_bits"),
    [
        (BPSKModulator(), 257),
        (QPSKModulator(), 258),
    ],
)
def test_modulators_restore_random_bits_without_noise(
    modulator: Modulator,
    num_bits: int,
) -> None:
    rng = np.random.default_rng(20260524)
    bits = rng.integers(0, 2, size=num_bits)

    recovered = modulator.demodulate(modulator.modulate(bits))

    np.testing.assert_array_equal(recovered, bits)


def test_qpsk_uses_gray_mapping_and_unit_average_energy() -> None:
    modulator = QPSKModulator()
    bits = np.array([0, 0, 0, 1, 1, 1, 1, 0])

    symbols = modulator.modulate(bits)

    expected = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) / np.sqrt(2)
    np.testing.assert_allclose(symbols, expected)
    assert symbols.shape == (4,)
    assert np.iscomplexobj(symbols)
    assert np.mean(np.abs(symbols) ** 2) == pytest.approx(1.0)


def test_qpsk_rejects_odd_number_of_bits() -> None:
    modulator = QPSKModulator()

    with pytest.raises(ValueError):
        modulator.modulate(np.array([0, 1, 0]))


@pytest.mark.parametrize("modulator", [BPSKModulator(), QPSKModulator()])
@pytest.mark.parametrize(
    "bits",
    [
        np.array([0, 1, 2]),
        np.array([[0, 1], [1, 0]]),
        np.array([], dtype=np.uint8),
    ],
)
def test_modulators_reject_invalid_bit_inputs(
    modulator: Modulator,
    bits: np.ndarray,
) -> None:
    with pytest.raises(ValueError):
        modulator.modulate(bits)


def test_16qam_uses_gray_mapping_and_unit_average_energy() -> None:
    modulator = QAM16Modulator()
    pam_bits = [(0, 0), (0, 1), (1, 1), (1, 0)]
    pam_levels = {
        (0, 0): -3,
        (0, 1): -1,
        (1, 1): 1,
        (1, 0): 3,
    }
    bit_groups = [(*i_bits, *q_bits) for i_bits in pam_bits for q_bits in pam_bits]
    bits = np.array(bit_groups, dtype=np.uint8).reshape(-1)

    symbols = modulator.modulate(bits)

    expected = np.array(
        [
            pam_levels[i_bits] + 1j * pam_levels[q_bits]
            for i_bits in pam_bits
            for q_bits in pam_bits
        ],
        dtype=np.complex128,
    ) / np.sqrt(10)
    np.testing.assert_allclose(symbols, expected)
    assert np.iscomplexobj(symbols)
    assert symbols.shape == (16,)
    assert np.mean(np.abs(symbols) ** 2) == pytest.approx(1.0)


def test_16qam_demodulate_restores_random_bits_without_noise() -> None:
    rng = np.random.default_rng(20260524)
    bits = rng.integers(0, 2, size=4 * 256)
    modulator = QAM16Modulator()

    recovered = modulator.demodulate(modulator.modulate(bits))

    np.testing.assert_array_equal(recovered, bits)


@pytest.mark.parametrize(
    "bits",
    [
        np.array([0, 1, 0]),
        np.array([0, 1, 0, 2]),
        np.array([], dtype=np.uint8),
        np.array([[0, 1, 0, 1]]),
    ],
)
def test_16qam_rejects_invalid_bit_inputs(bits: np.ndarray) -> None:
    modulator = QAM16Modulator()

    with pytest.raises(ValueError):
        modulator.modulate(bits)
