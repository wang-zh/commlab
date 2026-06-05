from __future__ import annotations

import numpy as np
import pytest

from commlab.metrics import bit_error_rate, evm_rms, symbol_error_rate


def test_bit_error_rate_is_zero_for_identical_bits() -> None:
    bits = np.array([0, 1, 1, 0, 1])

    assert bit_error_rate(bits, bits) == 0.0


def test_bit_error_rate_counts_bit_mismatches() -> None:
    tx_bits = np.array([0, 1, 1, 0])
    rx_bits = np.array([1, 1, 0, 0])

    assert bit_error_rate(tx_bits, rx_bits) == pytest.approx(0.5)


def test_bit_error_rate_rejects_different_lengths() -> None:
    with pytest.raises(ValueError):
        bit_error_rate(np.array([0, 1]), np.array([0, 1, 0]))


def test_bit_error_rate_is_one_for_opposite_bits() -> None:
    tx_bits = np.array([0, 1, 1, 0])
    rx_bits = np.array([1, 0, 0, 1])

    assert bit_error_rate(tx_bits, rx_bits) == 1.0


@pytest.mark.parametrize(
    ("tx_bits", "rx_bits"),
    [
        (np.array([], dtype=np.uint8), np.array([], dtype=np.uint8)),
        (np.array([[0, 1]]), np.array([[0, 1]])),
        (np.array([0, 2]), np.array([0, 1])),
        (np.array([0, 1]), np.array([0, 2])),
    ],
)
def test_bit_error_rate_rejects_invalid_bits(
    tx_bits: np.ndarray,
    rx_bits: np.ndarray,
) -> None:
    with pytest.raises(ValueError):
        bit_error_rate(tx_bits, rx_bits)


def test_symbol_error_rate_is_zero_for_identical_symbols() -> None:
    symbols = np.array([1 + 1j, -1 + 1j, -1 - 1j])

    assert symbol_error_rate(symbols, symbols) == 0.0


def test_symbol_error_rate_counts_symbol_mismatches() -> None:
    tx_symbols = np.array([1, 2, 3, 4])
    rx_symbols = np.array([1, 0, 3, 4])

    assert symbol_error_rate(tx_symbols, rx_symbols) == pytest.approx(0.25)


@pytest.mark.parametrize(
    ("tx_symbols", "rx_symbols"),
    [
        (np.array([1, 2]), np.array([1, 2, 3])),
        (np.array([]), np.array([])),
        (np.array([[1, 2]]), np.array([[1, 2]])),
    ],
)
def test_symbol_error_rate_rejects_invalid_inputs(
    tx_symbols: np.ndarray,
    rx_symbols: np.ndarray,
) -> None:
    with pytest.raises(ValueError):
        symbol_error_rate(tx_symbols, rx_symbols)


def test_evm_rms_is_zero_for_identical_symbols() -> None:
    symbols = np.array([1 + 1j, -1 + 1j])

    assert evm_rms(symbols, symbols) == 0.0


def test_evm_rms_matches_known_value() -> None:
    reference = np.array([1.0, 1.0])
    measured = np.array([2.0, 1.0])

    assert evm_rms(reference, measured) == pytest.approx(np.sqrt(0.5))


@pytest.mark.parametrize(
    ("reference", "measured"),
    [
        (np.array([1, 2]), np.array([1, 2, 3])),
        (np.array([]), np.array([])),
        (np.array([[1, 2]]), np.array([[1, 2]])),
        (np.array([0, 0]), np.array([0, 1])),
    ],
)
def test_evm_rms_rejects_invalid_inputs(
    reference: np.ndarray,
    measured: np.ndarray,
) -> None:
    with pytest.raises(ValueError):
        evm_rms(reference, measured)
