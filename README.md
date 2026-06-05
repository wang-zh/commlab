# CommLab

CommLab 是一个用于学习和原型验证数字通信系统的交互式通信算法实验室。

它帮助用户通过可视化方式理解：

- BPSK / QPSK / QAM 调制
- AWGN 和 Rayleigh 信道
- 星座图
- BER 曲线
- EVM and SNR
- 后续版本中的 OFDM、同步、信道估计和 MIMO

## 快速开始

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app/streamlit_app.py
```

## 本地开发

```bash
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
```

## 示例脚本

```bash
python examples/qpsk_awgn.py
python examples/ber_curve_awgn.py
```

## MVP 功能

- BPSK / QPSK / 16QAM 调制与解调
- AWGN 信道
- BER / SER / EVM 指标
- 交互式星座图可视化
- BER vs SNR 曲线
- 接收信号时域波形
- Streamlit 本地 Demo

## 当前限制

- 当前只支持 AWGN 信道。
- 暂不支持 Rayleigh、OFDM、同步、信道估计、MIMO 或 SDR/IQ 文件分析。

## 路线图

- Phase 1：数字调制与信道可视化
- Phase 2：OFDM 基础收发链路
- Phase 3：同步与信道估计
- Phase 4：MIMO 与波束成形
- Phase 5：SDR / IQ 信号分析

## 目标用户

- 通信工程学生
- DSP 和无线通信学习者
- 通信算法求职者
- SDR 爱好者
- 无线/IoT 工程师
