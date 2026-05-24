# CommLab

CommLab is an interactive communication algorithm lab for learning and prototyping digital communication systems.

It helps users visualize and understand:

- BPSK / QPSK / QAM modulation
- AWGN and Rayleigh channels
- Constellation diagrams
- BER curves
- EVM and SNR
- OFDM, synchronization, channel estimation, and MIMO in future releases

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Development

```bash
pytest
ruff check .
ruff format .
```

## MVP Features

- BPSK / QPSK / 16QAM modulation and demodulation
- AWGN channel
- Rayleigh flat fading channel
- BER / SER / EVM metrics
- Interactive constellation visualization
- BER vs SNR curve
- Streamlit local demo

The first scaffold only sets up the package, dependency files, a minimal Streamlit page, and a smoke test. Algorithm implementations will be added in focused follow-up tasks.

## Roadmap

- Phase 1: Digital modulation and channel visualization
- Phase 2: OFDM basic transceiver
- Phase 3: Synchronization and channel estimation
- Phase 4: MIMO and beamforming
- Phase 5: SDR / IQ signal analysis

## Target Users

- Communication engineering students
- DSP and wireless communication learners
- Communication algorithm job seekers
- SDR hobbyists
- Wireless/IoT engineers
