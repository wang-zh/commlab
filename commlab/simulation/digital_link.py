"""数字通信链路仿真。"""

from __future__ import annotations

from typing import Any

import numpy as np

from commlab.channel import AWGNChannel
from commlab.metrics import bit_error_rate, evm_rms
from commlab.modulation import BPSKModulator, Modulator, QAM16Modulator, QPSKModulator


def _create_modulator(name: str) -> tuple[str, Modulator]:
    normalized = name.upper()
    if normalized == "BPSK":
        return normalized, BPSKModulator()
    if normalized == "QPSK":
        return normalized, QPSKModulator()
    if normalized == "16QAM":
        return normalized, QAM16Modulator()
    raise ValueError(f"不支持的 modulation: {name}")


def _validate_channel(name: str) -> str:
    normalized = name.upper()
    if normalized != "AWGN":
        raise ValueError(f"不支持的 channel: {name}")
    return normalized


def simulate_digital_link(
    modulation: str,
    channel: str,
    snr_db: float,
    num_bits: int,
    seed: int | None = None,
) -> dict[str, Any]:
    """仿真 BPSK/QPSK/16QAM over AWGN 的数字通信链路。

    如果请求的 num_bits 不是每符号 bit 数的整数倍，会向下修正到最近的整数倍。
    返回 metadata 中的 requested_num_bits 是用户请求值，num_bits 是实际发送值。
    """

    if num_bits <= 0:
        raise ValueError("num_bits 必须为正整数")

    modulation_name, modulator = _create_modulator(modulation)
    channel_name = _validate_channel(channel)
    requested_num_bits = num_bits
    actual_num_bits = num_bits - (num_bits % modulator.bits_per_symbol)
    if actual_num_bits < modulator.bits_per_symbol:
        raise ValueError("num_bits 修正后小于每符号 bit 数")

    rng = np.random.default_rng(seed)
    tx_bits = rng.integers(0, 2, size=actual_num_bits, dtype=np.uint8)
    tx_symbols = modulator.modulate(tx_bits)
    channel_seed = None if seed is None else seed + 1
    rx_symbols = AWGNChannel().transmit(tx_symbols, snr_db=snr_db, seed=channel_seed)
    rx_bits = modulator.demodulate(rx_symbols)
    ber = bit_error_rate(tx_bits, rx_bits)
    evm = evm_rms(tx_symbols, rx_symbols)

    return {
        "tx_bits": tx_bits,
        "rx_bits": rx_bits,
        "tx_symbols": tx_symbols,
        "rx_symbols": rx_symbols,
        "ber": ber,
        "evm": evm,
        "metadata": {
            "modulation": modulation_name,
            "channel": channel_name,
            "snr_db": snr_db,
            "requested_num_bits": requested_num_bits,
            "num_bits": actual_num_bits,
            "seed": seed,
        },
    }


def simulate_ber_curve(
    modulation: str,
    channel: str,
    snr_db_list: list[float],
    num_bits: int,
    seed: int | None = None,
) -> dict[str, Any]:
    """对多个 SNR 点重复数字链路仿真，生成 BER 曲线数据。"""

    snr_values = list(snr_db_list)
    if not snr_values:
        raise ValueError("snr_db_list 不能为空")
    if not np.all(np.isfinite(snr_values)):
        raise ValueError("snr_db_list 中所有 SNR 都必须是有限数")

    ber_values: list[float] = []
    point_metadata: dict[str, Any] | None = None
    for index, snr_db in enumerate(snr_values):
        point_seed = None if seed is None else seed + index
        result = simulate_digital_link(
            modulation=modulation,
            channel=channel,
            snr_db=snr_db,
            num_bits=num_bits,
            seed=point_seed,
        )
        ber_values.append(result["ber"])
        if point_metadata is None:
            point_metadata = result["metadata"]

    assert point_metadata is not None

    return {
        "snr_db_list": snr_values,
        "ber_list": ber_values,
        "snr_db": snr_values,
        "ber": ber_values,
        "metadata": {
            "modulation": point_metadata["modulation"],
            "channel": point_metadata["channel"],
            "requested_num_bits": point_metadata["requested_num_bits"],
            "num_bits": point_metadata["num_bits"],
            "seed": seed,
        },
    }
