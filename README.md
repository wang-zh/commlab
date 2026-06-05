# CommLab

用 Python 可视化学习通信算法：从 QPSK 星座图到 BER 曲线

CommLab 是一个面向通信算法学习和基础仿真的 Python 项目。
v0.1 支持 BPSK、QPSK、16QAM 调制解调，AWGN 信道，以及 BER、SER、EVM 指标。
它适合想把数字通信公式变成可运行代码、可视化图形和可复现实验的读者。
这个项目的目标不是替代大型通信工具箱，而是帮助你看清最小数字通信链路如何一步步工作。

## Demo

> TODO: add Streamlit demo GIF showing QPSK constellation and BER curve.

本地 Demo 可以选择 BPSK、QPSK、16QAM，设置信道为 AWGN，并调节 SNR。
你可以观察星座图如何随噪声变化，查看 BER / EVM 指标，生成 BER vs SNR 曲线，查看接收波形，并下载 CSV 数据继续分析。

## 适合谁？

- 通信算法初学者
- 通信、电子、信息工程学生
- 准备用通信算法项目作品集求职的人
- 想用 Python 学习数字通信算法的人
- 刚进入无线、DSP、IoT 或通信仿真方向的工程新人

## Features

### Modulation

- BPSK
- QPSK
- 16QAM

### Channel

- AWGN

### Metrics

- BER
- SER
- EVM

### Visualization

- Constellation diagram
- BER vs SNR curve
- Waveform plot

### App

- Streamlit local demo

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
.venv\Scripts\python.exe examples/qpsk_awgn.py
.venv\Scripts\python.exe examples/ber_curve_awgn.py
.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
```

## 复现文章中的图

如果你是从《用 Python 从零画出 QPSK 星座图》或《BER 曲线到底怎么仿真出来》进入这个项目，可以先运行示例脚本：

```bash
.venv\Scripts\python.exe examples/qpsk_awgn.py
.venv\Scripts\python.exe examples/ber_curve_awgn.py
```

也可以启动 Streamlit Demo：

```bash
.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
```

在页面中选择 QPSK / AWGN，调节 SNR，观察星座图从清晰到发散的变化，再查看对应的 BER 曲线。

## 最小通信链路

```markdown
bits
→ modulation
→ AWGN channel
→ demodulation
→ BER / EVM
→ visualization
```

`bits` 是随机生成的发送比特。
`modulation` 将比特映射到 BPSK、QPSK 或 16QAM 星座点。
`AWGN channel` 给发送符号叠加高斯白噪声。
`demodulation` 将接收符号判决回比特。
`BER / EVM` 用来衡量误码率和星座误差。
`visualization` 把星座图、BER 曲线和波形画出来，方便观察链路行为。

## Example usage

```python
from commlab.simulation import simulate_digital_link

result = simulate_digital_link(
    modulation="QPSK",
    channel="AWGN",
    snr_db=8,
    num_bits=10_000,
    seed=1,
)

print(result["ber"])
print(result["evm"])
```

## Project structure

```text
commlab/
├── modulation/
├── channel/
├── metrics/
├── simulation/
├── visualization/
app/
examples/
tests/
docs/
```

- `commlab/modulation/`: BPSK、QPSK、16QAM 调制解调器。
- `commlab/channel/`: AWGN 信道模型。
- `commlab/metrics/`: BER、SER、EVM 等评估指标。
- `commlab/simulation/`: 数字通信链路和 BER 曲线仿真入口。
- `commlab/visualization/`: 星座图、BER 曲线、波形图绘制函数。
- `app/`: Streamlit 本地可视化 Demo。
- `examples/`: 可直接运行的命令行示例。
- `tests/`: pytest 测试用例。
- `docs/`: 实施计划和任务日志等项目文档。

## Current limitations

- 当前只支持 AWGN 信道。
- 暂不支持 Rayleigh fading、OFDM、MIMO、信道编码、SDR/IQ。
- 当前主要用于学习和基础仿真，不是 MATLAB Communications Toolbox 或 GNU Radio 的替代品。

## Roadmap

- Rayleigh flat fading
- OFDM baseband chain
- Channel estimation
- Synchronization
- MIMO detection
- SDR/IQ signal analysis
- Jupyter Notebook tutorials
- Article series

## Article series

1. 用 Python 从零画出 QPSK 星座图
2. BER 曲线到底怎么仿真出来？
3. 16QAM 为什么比 QPSK 更怕噪声？
4. 我做了一个通信算法可视化小工具：CommLab v0.1

Links will be added after publishing.

## Follow the project

- Star this project
- Watch future releases
- Try the local demo
- Open an issue with questions or examples you want to see
- Follow upcoming tutorials

> Community / article links will be added after the first release.
