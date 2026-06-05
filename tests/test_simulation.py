from __future__ import annotations

import numpy as np
import pytest

from commlab.simulation import simulate_ber_curve, simulate_digital_link


def test_simulate_digital_link_returns_required_fields() -> None:
    result = simulate_digital_link(
        modulation="QPSK",
        channel="AWGN",
        snr_db=12,
        num_bits=2_000,
        seed=123,
    )

    assert set(result) == {
        "tx_bits",
        "rx_bits",
        "tx_symbols",
        "rx_symbols",
        "ber",
        "evm",
        "metadata",
    }
    assert result["tx_bits"].shape == result["rx_bits"].shape
    assert result["tx_symbols"].shape == result["rx_symbols"].shape
    assert result["metadata"] == {
        "modulation": "QPSK",
        "channel": "AWGN",
        "snr_db": 12,
        "requested_num_bits": 2_000,
        "num_bits": 2_000,
        "seed": 123,
    }
    assert result["evm"] >= 0.0


def test_high_snr_has_lower_ber_than_low_snr() -> None:
    low_snr = simulate_digital_link("QPSK", "AWGN", snr_db=-2, num_bits=20_000, seed=7)
    high_snr = simulate_digital_link("QPSK", "AWGN", snr_db=12, num_bits=20_000, seed=7)

    assert high_snr["ber"] < low_snr["ber"]
    assert high_snr["ber"] < 0.02


@pytest.mark.parametrize("modulation", ["BPSK", "QPSK", "16QAM"])
def test_simulate_digital_link_supports_modulations(modulation: str) -> None:
    result = simulate_digital_link(modulation, "AWGN", snr_db=8, num_bits=1_000, seed=5)

    assert result["tx_bits"].shape == (1_000,)
    assert result["tx_bits"].shape == result["rx_bits"].shape
    assert result["tx_symbols"].shape == result["rx_symbols"].shape
    assert result["metadata"]["modulation"] == modulation


def test_simulate_digital_link_rejects_unsupported_modulation() -> None:
    with pytest.raises(ValueError):
        simulate_digital_link("64QAM", "AWGN", snr_db=8, num_bits=1_000)


def test_simulate_digital_link_rejects_unsupported_channel() -> None:
    with pytest.raises(ValueError):
        simulate_digital_link("QPSK", "Rayleigh", snr_db=8, num_bits=1_000)


def test_qpsk_num_bits_is_rounded_down_to_symbol_boundary() -> None:
    result = simulate_digital_link("QPSK", "AWGN", snr_db=8, num_bits=999, seed=1)

    assert result["tx_bits"].shape == (998,)
    assert result["metadata"]["requested_num_bits"] == 999
    assert result["metadata"]["num_bits"] == 998


@pytest.mark.parametrize("num_bits", [0, -1, 1])
def test_simulate_digital_link_rejects_invalid_num_bits(num_bits: int) -> None:
    with pytest.raises(ValueError):
        simulate_digital_link("QPSK", "AWGN", snr_db=8, num_bits=num_bits)


def test_simulate_digital_link_is_reproducible_with_seed() -> None:
    first = simulate_digital_link("BPSK", "AWGN", snr_db=5, num_bits=1_000, seed=9)
    second = simulate_digital_link("BPSK", "AWGN", snr_db=5, num_bits=1_000, seed=9)

    np.testing.assert_array_equal(first["tx_bits"], second["tx_bits"])
    np.testing.assert_allclose(first["rx_symbols"], second["rx_symbols"])
    assert first["ber"] == second["ber"]
    assert first["evm"] == second["evm"]


def test_simulate_ber_curve_returns_snr_and_ber_lists() -> None:
    result = simulate_ber_curve(
        modulation="QPSK",
        channel="AWGN",
        snr_db_list=[0, 4, 8],
        num_bits=4_000,
        seed=21,
    )

    assert result["snr_db_list"] == [0, 4, 8]
    assert result["ber_list"] == result["ber"]
    assert result["snr_db"] == [0, 4, 8]
    assert len(result["ber"]) == 3
    assert result["ber"][0] > result["ber"][-1]
    assert result["metadata"] == {
        "modulation": "QPSK",
        "channel": "AWGN",
        "requested_num_bits": 4_000,
        "num_bits": 4_000,
        "seed": 21,
    }


def test_simulate_ber_curve_rejects_empty_snr_list() -> None:
    with pytest.raises(ValueError):
        simulate_ber_curve("QPSK", "AWGN", snr_db_list=[], num_bits=4_000, seed=21)


@pytest.mark.parametrize("snr_db_list", [[0, np.inf], [0, -np.inf], [0, np.nan]])
def test_simulate_ber_curve_rejects_non_finite_snr_values(
    snr_db_list: list[float],
) -> None:
    with pytest.raises(ValueError):
        simulate_ber_curve("QPSK", "AWGN", snr_db_list=snr_db_list, num_bits=4_000, seed=21)


def test_simulate_ber_curve_metadata_reflects_adjusted_num_bits() -> None:
    result = simulate_ber_curve(
        modulation="QPSK",
        channel="AWGN",
        snr_db_list=[0, 4],
        num_bits=999,
        seed=21,
    )

    assert result["metadata"]["requested_num_bits"] == 999
    assert result["metadata"]["num_bits"] == 998
