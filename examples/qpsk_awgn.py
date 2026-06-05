"""运行 QPSK over AWGN 示例并打印 BER/EVM。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from commlab.simulation import simulate_digital_link


def main() -> None:
    result = simulate_digital_link(
        modulation="QPSK",
        channel="AWGN",
        snr_db=10,
        num_bits=10_000,
        seed=20260524,
    )
    metadata = result["metadata"]
    print(
        "QPSK over AWGN "
        f"(SNR={metadata['snr_db']} dB, bits={metadata['num_bits']}, seed={metadata['seed']})"
    )
    print(f"BER: {result['ber']:.6e}")
    print(f"EVM: {result['evm']:.6e}")


if __name__ == "__main__":
    main()
