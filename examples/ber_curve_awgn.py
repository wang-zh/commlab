"""运行 QPSK over AWGN BER 曲线示例。"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from commlab.simulation import simulate_ber_curve


def main() -> None:
    snr_db_list = [-2, 0, 2, 4, 6, 8, 10]
    result = simulate_ber_curve(
        modulation="QPSK",
        channel="AWGN",
        snr_db_list=snr_db_list,
        num_bits=20_000,
        seed=20260524,
    )

    metadata = result["metadata"]
    print(f"QPSK over AWGN BER curve (bits={metadata['num_bits']}, seed={metadata['seed']})")
    for snr_db, ber in zip(result["snr_db_list"], result["ber_list"], strict=True):
        print(f"SNR={snr_db:>5} dB, BER={ber:.6e}")


if __name__ == "__main__":
    main()
