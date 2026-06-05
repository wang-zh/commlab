## Task 0 - 固定当前项目状态

- Status: Done
- Modified files:
  - `docs/TASK_LOG.md`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest -q`
- Test result:
  - Passed: `22 passed, 1 warning`
- Notes:
  - Confirmed project root: `C:\Users\10637\Documents\home\Communication\commlab`
  - Current baseline already includes BPSK/QPSK, AWGN, BER, basic simulation, basic visualization, and a minimal Streamlit app.
  - Current gaps remain: 16QAM, SER, EVM, waveform plotting, stronger validation, BER curve metadata, examples, and full Streamlit demo.
  - Existing worktree has pre-existing modified/untracked files; continue without reverting unrelated changes.
- Next task:
  - Task 1

## Task 1 - 补强 BPSK/QPSK 测试和 bit 输入校验

- Status: Done
- Modified files:
  - `tests/test_modulation.py`
  - `commlab/modulation/base.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_modulation.py -q`
- Test result:
  - Passed: `11 passed, 1 warning`
- Notes:
  - Added parameterized BPSK/QPSK roundtrip and invalid input tests.
  - BPSK mapping now asserts numeric ndarray values without requiring complex dtype.
  - Added shared empty bit-array validation in `validate_binary_bits`.
- Next task:
  - Task 2

## Task 2 - 实现 16QAM 调制解调

- Status: Done
- Modified files:
  - `tests/test_modulation.py`
  - `commlab/modulation/qam.py`
  - `commlab/modulation/__init__.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_modulation.py -q`
- Test result:
  - Passed: `17 passed, 1 warning`
- Notes:
  - Added `QAM16Modulator` with square 16QAM and I/Q 4-PAM Gray mapping.
  - Average-energy test constructs all 16 constellation points exactly once.
  - Added 16QAM roundtrip and invalid input coverage.
- Next task:
  - Task 3

## Task 3 - 补强 AWGNChannel 校验

- Status: Done
- Modified files:
  - `tests/test_channel.py`
  - `commlab/channel/awgn.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_channel.py -q`
- Test result:
  - Passed: `10 passed, 1 warning`
- Notes:
  - Added AWGN seed reproducibility, different-seed, real output, complex output, shape validation, and finite SNR validation tests.
  - Added minimal one-dimensional signal and finite `snr_db` validation.
- Next task:
  - Task 4

## Task 4 - 实现 BER / SER / EVM 指标

- Status: Done
- Modified files:
  - `tests/test_metrics.py`
  - `commlab/metrics/ber.py`
  - `commlab/metrics/ser.py`
  - `commlab/metrics/evm.py`
  - `commlab/metrics/__init__.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_metrics.py -q`
- Test result:
  - Passed: `19 passed, 1 warning`
- Notes:
  - Added BER validation for shape, emptiness, and binary values.
  - Added discrete `symbol_error_rate` without tolerance.
  - Added RMS `evm_rms` with zero-reference-power validation.
- Next task:
  - Task 5

## Task 5 - 完成单次数字链路闭环

- Status: Done
- Modified files:
  - `tests/test_simulation.py`
  - `commlab/simulation/digital_link.py`
  - `examples/qpsk_awgn.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_simulation.py -q`
  - `.venv\Scripts\python.exe examples/qpsk_awgn.py`
- Test result:
  - Passed: `13 passed, 1 warning`
  - Example output included `BER: 1.000000e-03` and `EVM: 3.158765e-01`
- Notes:
  - Added `16QAM` support to single-link simulation.
  - Added AWGN-only EVM between `tx_symbols` and `rx_symbols`.
  - Added `requested_num_bits`, actual `num_bits`, and `seed` metadata.
  - Implemented downward `num_bits` correction to symbol boundaries.
- Next task:
  - Task 6

## Task 6 - 完成 BER 曲线仿真和示例

- Status: Done
- Modified files:
  - `tests/test_simulation.py`
  - `commlab/simulation/digital_link.py`
  - `examples/ber_curve_awgn.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_simulation.py -q`
  - `.venv\Scripts\python.exe examples/ber_curve_awgn.py`
- Test result:
  - Passed: `18 passed, 1 warning`
  - Example output covered SNR points from `-2` dB through `10` dB.
- Notes:
  - Added `snr_db_list` / `ber_list` while preserving `snr_db` / `ber` compatibility aliases.
  - Added empty and non-finite SNR validation.
  - Added BER curve metadata with `requested_num_bits`, actual `num_bits`, and `seed`.
- Next task:
  - Task 7

## Task 7 - 完成 Plotly 可视化模块

- Status: Done
- Modified files:
  - `tests/test_visualization.py`
  - `commlab/visualization/constellation.py`
  - `commlab/visualization/ber_curve.py`
  - `commlab/visualization/waveform.py`
  - `commlab/visualization/__init__.py`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest tests/test_visualization.py -q`
- Test result:
  - Passed: `11 passed, 1 warning`
- Notes:
  - Added empty input validation for constellation plotting.
  - Added BER curve validation and display-only `1e-12` floor for zero BER on log-scale plots.
  - Added reusable waveform plotting with real and imaginary traces.
- Next task:
  - Task 8

## Task 8 - 完成 Streamlit 本地 Demo 和 README

- Status: Done
- Modified files:
  - `app/streamlit_app.py`
  - `README.md`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest -q`
  - `.venv\Scripts\python.exe examples/qpsk_awgn.py`
  - `.venv\Scripts\python.exe examples/ber_curve_awgn.py`
  - `.venv\Scripts\python.exe -m py_compile app/streamlit_app.py`
- Test result:
  - Passed: `76 passed, 1 warning`
  - `qpsk_awgn.py` printed BER/EVM.
  - `ber_curve_awgn.py` printed BER values across seven SNR points.
  - `app/streamlit_app.py` passed `py_compile`.
- Notes:
  - Streamlit app now supports BPSK/QPSK/16QAM, configurable AWGN SNR, bit count, seed, BER curve range, BER/EVM cards, constellation, BER curve, waveform, code snippet, and CSV export.
  - Streamlit manual UI verification pending; app passed py_compile and full tests.
  - README updated with current commands, examples, supported features, and limitations.
- Next task:
  - Task 9

## Task 9 - 最终质量门

- Status: Done
- Modified files:
  - `app/streamlit_app.py`
  - `README.md`
  - `commlab/channel/awgn.py`
  - `commlab/metrics/ber.py`
  - `commlab/metrics/evm.py`
  - `commlab/metrics/ser.py`
  - `commlab/modulation/base.py`
  - `commlab/modulation/qam.py`
  - `commlab/simulation/digital_link.py`
  - `commlab/visualization/ber_curve.py`
  - `commlab/visualization/constellation.py`
  - `commlab/visualization/waveform.py`
  - `examples/qpsk_awgn.py`
  - `examples/ber_curve_awgn.py`
  - `tests/test_channel.py`
  - `tests/test_metrics.py`
  - `tests/test_modulation.py`
  - `tests/test_simulation.py`
  - `tests/test_visualization.py`
  - `docs/TASK_LOG.md`
- Tests run:
  - `.venv\Scripts\python.exe -m pytest -q`
  - `.venv\Scripts\python.exe -m ruff check .`
  - `.venv\Scripts\python.exe -m ruff format --check .`
  - `.venv\Scripts\python.exe examples/qpsk_awgn.py`
  - `.venv\Scripts\python.exe examples/ber_curve_awgn.py`
  - `.venv\Scripts\python.exe -m py_compile app/streamlit_app.py`
- Test result:
  - Passed: `76 passed, 1 warning`
  - Passed: `ruff check .`
  - Passed: `ruff format --check .`
  - `qpsk_awgn.py` printed `BER: 1.000000e-03` and `EVM: 3.158765e-01`
  - `ber_curve_awgn.py` printed BER values for SNR `-2, 0, 2, 4, 6, 8, 10`
  - `app/streamlit_app.py` passed `py_compile`
- Notes:
  - Initial `ruff format --check .` failed, so `.venv\Scripts\python.exe -m ruff format .` was run and all final ruff checks were rerun successfully.
  - Fallback/slop scan found no fallback-like code in implementation files; matches were only in plan/log text.
  - Streamlit manual UI verification pending; app passed py_compile and full automated checks.
- Next task:
  - None
