from __future__ import annotations

import numpy as np
import pytest

from commlab.channel import AWGNChannel


def test_awgn_is_reproducible_with_same_seed() -> None:
    channel = AWGNChannel()
    signal = np.ones(1_000, dtype=np.float64)

    first = channel.transmit(signal, snr_db=8, seed=20260524)
    second = channel.transmit(signal, snr_db=8, seed=20260524)

    np.testing.assert_allclose(first, second)


def test_awgn_outputs_usually_differ_with_different_seeds() -> None:
    channel = AWGNChannel()
    signal = np.ones(1_000, dtype=np.float64)

    first = channel.transmit(signal, snr_db=8, seed=1)
    second = channel.transmit(signal, snr_db=8, seed=2)

    assert not np.allclose(first, second)


def test_awgn_noise_power_drops_when_snr_increases() -> None:
    channel = AWGNChannel()
    signal = np.ones(50_000, dtype=np.float64)

    low_snr_output = channel.transmit(signal, snr_db=0, seed=7)
    high_snr_output = channel.transmit(signal, snr_db=20, seed=7)

    low_snr_noise_power = np.mean(np.abs(low_snr_output - signal) ** 2)
    high_snr_noise_power = np.mean(np.abs(high_snr_output - signal) ** 2)
    assert high_snr_noise_power < low_snr_noise_power / 50


def test_awgn_adds_complex_noise_to_complex_input() -> None:
    channel = AWGNChannel()
    signal = np.ones(20_000, dtype=np.complex128) * (1 + 1j)

    output = channel.transmit(signal, snr_db=10, seed=11)
    noise = output - signal

    assert np.iscomplexobj(output)
    assert np.var(np.real(noise)) > 0
    assert np.var(np.imag(noise)) > 0


def test_awgn_keeps_real_output_for_real_input() -> None:
    channel = AWGNChannel()
    signal = np.ones(20_000, dtype=np.float64)

    output = channel.transmit(signal, snr_db=10, seed=11)

    assert not np.iscomplexobj(output)
    assert np.issubdtype(output.dtype, np.floating)


@pytest.mark.parametrize(
    "signal",
    [
        np.array([], dtype=np.float64),
        np.ones((2, 2), dtype=np.float64),
    ],
)
def test_awgn_rejects_invalid_signal_shapes(signal: np.ndarray) -> None:
    channel = AWGNChannel()

    with pytest.raises(ValueError):
        channel.transmit(signal, snr_db=10, seed=11)


@pytest.mark.parametrize("snr_db", [np.inf, -np.inf, np.nan])
def test_awgn_rejects_non_finite_snr(snr_db: float) -> None:
    channel = AWGNChannel()

    with pytest.raises(ValueError):
        channel.transmit(np.ones(10, dtype=np.float64), snr_db=snr_db, seed=11)
