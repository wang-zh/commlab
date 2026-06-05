# CommLab AWGN 数字通信链路 Demo Implementation Plan

For agentic workers:
Preferred execution mode: use `superpowers:subagent-driven-development` if available.
Fallback execution mode: use `superpowers:executing-plans` if available.
If neither is available, follow this plan task-by-task manually.

Execution requirements:
- Do not skip tasks.
- After each task, run the specified verification command.
- Record the result in `docs/TASK_LOG.md`.
- If a task fails verification, stop and report the failure before continuing.

**Goal:** 在现有 BPSK/QPSK、AWGN、BER、Plotly 和 Streamlit 最小实现基础上，增量完成 `bits -> BPSK/QPSK/16QAM -> AWGN -> demodulation -> BER/EVM -> BER curve -> Plotly -> Streamlit local demo` 的可测试闭环。

**Architecture:** 保持现有 package 分层：`modulation` 只负责符号映射和 hard decision，`channel` 只负责信道传输，`metrics` 只负责指标计算，`simulation` 负责链路编排，`visualization` 返回 Plotly `Figure`，`app` 只调用 package API。优先补齐测试和输入校验，再逐层扩展功能，不做整仓重构。

**Tech Stack:** Python 3.11+、NumPy、Plotly、Streamlit、pytest、ruff。计划不引入新的运行时依赖。

---

## 当前基线

- 项目根目录：`C:\Users\10637\Documents\home\Communication\commlab`
- 文档位置：`docs/IMPLEMENTATION_PLAN.md`
- 真实测试环境：`.venv\Scripts\python.exe -m pytest -q`
- 当前测试结果：`22 passed, 1 warning`
- 裸 `pytest -q` 使用系统 Python 3.14，当前会在收集阶段失败，原因是未加载项目包和依赖：`ModuleNotFoundError: No module named 'commlab'`、`ModuleNotFoundError: No module named 'plotly'`
- 现有实现：
  - `commlab/modulation/base.py` 有 `Modulator` 和 `validate_binary_bits`
  - `commlab/modulation/bpsk.py` 有 `BPSKModulator`
  - `commlab/modulation/qpsk.py` 有 `QPSKModulator`
  - `commlab/channel/awgn.py` 有最小 `AWGNChannel`
  - `commlab/metrics/ber.py` 有最小 `bit_error_rate`
  - `commlab/simulation/digital_link.py` 有 BPSK/QPSK over AWGN 和 BER 曲线雏形
  - `commlab/visualization/constellation.py` 和 `commlab/visualization/ber_curve.py` 已返回 Plotly Figure
  - `app/streamlit_app.py` 已有最小 Streamlit 页面
  - `examples/qpsk_awgn.py` 已能打印 BER
- 主要缺口：
  - `BPSK/QPSK` 缺少空输入测试和部分参数化测试
  - `16QAM` 未实现
  - `AWGNChannel` 缺少一维输入和有限 `snr_db` 校验
  - `SER`、`EVM` 未实现，`BER` 缺少二进制输入校验
  - `simulate_digital_link` 缺少 `16QAM`、`EVM`、`seed` / `requested_num_bits` metadata 和 `num_bits` 向下修正策略
  - `simulate_ber_curve` 返回字段与目标不完全一致，缺少空列表和非有限 SNR 校验
  - `plot_waveform` 未实现，现有可视化缺少空输入和长度校验
  - Streamlit 页面缺少 `16QAM`、EVM、波形、可配置 BER 曲线范围和 CSV 导出
  - `examples/ber_curve_awgn.py` 不存在

## 执行原则

- 每个阶段先写或更新对应测试，再做最小实现。
- 每个阶段只修改列出的文件；如果必须扩大范围，先在执行记录中说明原因。
- 保持现有公开接口尽量稳定；新增字段优先向后兼容。
- 所有随机过程都暴露 `seed`，并在测试中固定 `seed`。
- 算法正确性优先于 UI；Streamlit 中不写算法细节。
- 每个阶段结束运行阶段验收命令；最终再运行全量检查。
- 每完成一个 Task，必须把执行结果追加到 `docs/TASK_LOG.md`。
- Recommended first execution batch: Run Task 0 through Task 5 first, then stop for human review.
- Do not continue to Task 6-9 until Task 0-5 pass all verification commands.

## 执行日志

每完成一个 Task 都要追加记录到 `docs/TASK_LOG.md`。如果 `docs/TASK_LOG.md` 不存在，需要先创建。日志格式：

```markdown
## Task N - 标题

- Status: Done / Failed / Blocked
- Modified files:
- Tests run:
- Test result:
- Notes:
- Next task:
```

要求：

- 每完成一个 Task 必须追加日志。
- 如果测试失败，记录失败原因并停止执行后续 Task。
- `Status` 只能使用 `Done`、`Failed` 或 `Blocked`。
- `Next task` 写下一步要执行的 Task；如果失败或阻塞，写 `None until failure is reviewed`。

## 推荐执行边界

- 推荐第一批执行 Task 0 到 Task 5，然后停止等待人工 review。
- Task 0-5 完成底层通信链路闭环：BPSK/QPSK/16QAM、AWGN、BER/EVM 和单次数字链路。
- Task 6-9 属于 BER 曲线、可视化、Streamlit 和最终质量门。
- 只有 Task 0-5 的所有验证命令都通过后，才能继续 Task 6-9。

## 文件边界

- `commlab/modulation/base.py`：共享 bit 输入校验。
- `commlab/modulation/bpsk.py`：BPSK 映射 `0 -> -1`、`1 -> +1` 和 hard decision。
- `commlab/modulation/qpsk.py`：QPSK Gray mapping、单位平均符号能量和 hard decision。
- `commlab/modulation/qam.py`：新增 `QAM16Modulator`，只包含 16QAM 方形星座逻辑。
- `commlab/modulation/__init__.py`：导出 `QAM16Modulator`。
- `commlab/channel/base.py`：信道抽象接口，原则上不改签名。
- `commlab/channel/awgn.py`：AWGN 输入校验、噪声生成和 seed 复现。
- `commlab/channel/__init__.py`：保持当前导出。
- `commlab/metrics/ber.py`：强化 BER 校验。
- `commlab/metrics/ser.py`：新增 SER。
- `commlab/metrics/evm.py`：新增 RMS EVM。
- `commlab/metrics/__init__.py`：导出 `bit_error_rate`、`symbol_error_rate`、`evm_rms`。
- `commlab/simulation/digital_link.py`：调制器选择、链路闭环、BER/EVM、BER 曲线。
- `commlab/simulation/__init__.py`：保持当前导出。
- `commlab/visualization/constellation.py`：星座图输入校验和坐标轴命名。
- `commlab/visualization/ber_curve.py`：BER 曲线输入校验。
- `commlab/visualization/waveform.py`：新增波形图。
- `commlab/visualization/__init__.py`：导出 `plot_waveform`。
- `app/streamlit_app.py`：本地 Demo 页面，只编排 package API 和展示结果。
- `examples/qpsk_awgn.py`：打印 QPSK + AWGN 参数、BER、EVM。
- `examples/ber_curve_awgn.py`：新增多 SNR BER 打印示例。
- `tests/test_modulation.py`：调制器行为和错误输入测试。
- `tests/test_channel.py`：AWGN 行为和错误输入测试。
- `tests/test_metrics.py`：BER/SER/EVM 测试。
- `tests/test_simulation.py`：链路闭环和 BER 曲线测试。
- `tests/test_visualization.py`：Plotly Figure 测试。
- `README.md`：最终更新运行命令和当前功能列表。

---

## Task 0: 固定当前项目状态

**Files:**
- Read: `commlab/modulation/*.py`
- Read: `commlab/channel/*.py`
- Read: `commlab/metrics/*.py`
- Read: `commlab/simulation/*.py`
- Read: `commlab/visualization/*.py`
- Read: `tests/*.py`
- Read: `app/streamlit_app.py`
- Read: `examples/*.py`
- Read: `README.md`
- Create/Modify: `docs/TASK_LOG.md`

- [ ] **Step 1: 确认正确 Python 环境**

Run:

```bash
.venv\Scripts\python.exe -m pytest -q
```

Expected: 当前基线为 `22 passed`。如果裸 `pytest` 失败，不先改代码，优先确认是否未激活 `.venv`。

- [ ] **Step 2: 确认调制模块现状**

检查 `BPSKModulator`、`QPSKModulator` 和 `validate_binary_bits` 是否仍保持当前公开接口：

```python
modulate(bits: np.ndarray) -> np.ndarray
demodulate(symbols: np.ndarray) -> np.ndarray
bits_per_symbol: int
```

Expected: 不修改接口签名。

- [ ] **Step 3: 记录基线结论**

If `docs/TASK_LOG.md` does not exist, create it.

Append Task 0 baseline summary to `docs/TASK_LOG.md`：

- `.venv` 下全量测试通过
- 当前缺少 `16QAM`、`EVM`、`SER`、`waveform` 和完整 Streamlit 展示
- 当前 `simulate_digital_link` 对 QPSK 奇数 bit 数抛 `ValueError`，后续会按需求改为向下修正
- Next task: `Task 1`

## Task 1: 补强 BPSK/QPSK 测试和 bit 输入校验

**Files:**
- Modify: `tests/test_modulation.py`
- Modify: `commlab/modulation/base.py`
- Verify: `commlab/modulation/bpsk.py`
- Verify: `commlab/modulation/qpsk.py`

- [ ] **Step 1: 参数化已有 BPSK/QPSK roundtrip 测试**

在 `tests/test_modulation.py` 中用 `pytest.mark.parametrize` 覆盖：

- `BPSKModulator`：随机长度 `257`
- `QPSKModulator`：随机长度 `258`

Expected: 无噪声 `demodulate(modulate(bits))` 完全恢复原始 bits。

- [ ] **Step 2: 补充 BPSK mapping 测试**

保留或等价覆盖：

- 输入 `[0, 1, 1, 0]`
- 输出数值应等于 `[-1, 1, 1, -1]`
- dtype 可以是 float 或 complex，但必须是 numeric ndarray

Expected: `0 -> -1`，`1 -> +1` 不变。

- [ ] **Step 3: 补充 QPSK mapping、符号数和单位能量测试**

覆盖输入 `[0, 0, 0, 1, 1, 1, 1, 0]`，期望映射：

- `00 -> (1 + 1j) / sqrt(2)`
- `01 -> (-1 + 1j) / sqrt(2)`
- `11 -> (-1 - 1j) / sqrt(2)`
- `10 -> (1 - 1j) / sqrt(2)`

Expected:

- 8 个 bit 输出 4 个 complex symbol
- 平均符号能量接近 `1.0`

- [ ] **Step 4: 补充错误输入测试**

用参数化覆盖：

- BPSK/QPSK 输入包含非 `0/1`，抛 `ValueError`
- BPSK/QPSK 输入不是一维数组，抛 `ValueError`
- BPSK/QPSK 空数组，抛 `ValueError`
- QPSK bit 长度不是 `2` 的倍数，抛 `ValueError`

Expected: 只要求抛出 `ValueError`，不强制匹配具体错误消息。如果已有测试需要匹配消息，只匹配稳定关键词，例如 `bits` 或 `multiple`，避免因为中文/英文错误消息导致测试脆弱。

- [ ] **Step 5: 最小实现**

只在 `validate_binary_bits` 中新增空数组校验，避免在 BPSK/QPSK 中重复实现。保持现有二进制校验和一维校验语义。

Expected: BPSK/QPSK 自动共享空输入行为。

- [ ] **Step 6: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_modulation.py -q
```

Expected: `tests/test_modulation.py` 全部通过。

## Task 2: 实现 16QAM 调制解调

**Files:**
- Create: `commlab/modulation/qam.py`
- Modify: `commlab/modulation/__init__.py`
- Modify: `tests/test_modulation.py`

- [ ] **Step 1: 写 16QAM roundtrip 测试**

新增测试覆盖 `QAM16Modulator`：

- `bits_per_symbol == 4`
- 固定 seed 生成长度为 `4 * 256` 的 bits
- 无噪声 roundtrip 完全恢复 bits

Expected: 新测试先失败，原因是 `QAM16Modulator` 未导出或未实现。

- [ ] **Step 2: 写 16QAM Gray mapping 和单位能量测试**

约定 4 bit 分组顺序为 `[i0, i1, q0, q1]`：

- I 路使用 `[i0, i1]`
- Q 路使用 `[q0, q1]`
- 4-PAM Gray mapping：`00 -> -3`、`01 -> -1`、`11 -> +1`、`10 -> +3`
- 复数符号为 `(I + 1j * Q) / sqrt(10)`

测试至少覆盖 16 个星座点各出现一次，并断言平均符号能量接近 `1.0`。

For the average symbol energy test, construct all 16 constellation points exactly once.
Do not rely on random bits for this specific test.

- [ ] **Step 3: 写 16QAM 错误输入测试**

覆盖：

- bit 长度不是 `4` 的倍数，抛 `ValueError`
- 非 `0/1` 输入，抛 `ValueError`
- 空输入，抛 `ValueError`
- 非一维输入，抛 `ValueError`
- 输出是 complex ndarray

- [ ] **Step 4: 新增 `QAM16Modulator`**

实现约束：

- 继承 `Modulator`
- 复用 `validate_binary_bits`
- `bits_per_symbol` 返回 `4`
- `modulate` 使用查表方式实现 Gray mapping，整体除以 `sqrt(10)`
- `demodulate` 对 I/Q 两路分别做最近邻 hard decision，并映射回 `[i0, i1, q0, q1]`
- 不引入新依赖

- [ ] **Step 5: 更新公开导出**

在 `commlab/modulation/__init__.py` 中导出 `QAM16Modulator`，并加入 `__all__`。

Expected:

```python
from commlab.modulation import QAM16Modulator
```

可以正常工作。

- [ ] **Step 6: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_modulation.py -q
```

Expected: 调制相关测试全部通过。

## Task 3: 补强 AWGNChannel 校验

**Files:**
- Modify: `commlab/channel/awgn.py`
- Modify: `tests/test_channel.py`
- Verify: `commlab/channel/base.py`
- Verify: `commlab/channel/__init__.py`

- [ ] **Step 1: 补充 seed 复现测试**

测试相同 `seed`、相同输入、相同 `snr_db` 时输出完全一致或数值全等。

- [ ] **Step 2: 补充不同 seed 测试**

测试不同 `seed` 输出通常不同，使用固定非零功率输入，断言 `not np.allclose(first, second)`。

- [ ] **Step 3: 保留并强化 SNR 噪声功率测试**

继续使用大样本信号，断言高 SNR 的噪声功率显著小于低 SNR。

- [ ] **Step 4: 补充 real/complex dtype 行为测试**

覆盖：

- real 输入输出不是 complex
- complex 输入输出是 complex
- complex 噪声的 I/Q 分量方差都大于 0

- [ ] **Step 5: 补充错误输入测试**

覆盖：

- 空数组抛 `ValueError`
- 非一维数组抛 `ValueError`
- `snr_db=np.inf`、`snr_db=-np.inf`、`snr_db=np.nan` 抛 `ValueError`

- [ ] **Step 6: 最小实现**

在 `AWGNChannel.transmit` 内新增：

- `signal.ndim == 1` 校验
- `signal.size > 0` 校验保留
- `np.isfinite(snr_db)` 校验

保持现有噪声功率公式：

```text
signal_power = mean(abs(x) ** 2)
snr_linear = 10 ** (snr_db / 10)
noise_power = signal_power / snr_linear
```

- [ ] **Step 7: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_channel.py -q
```

Expected: 信道相关测试全部通过。

## Task 4: 实现 BER / SER / EVM 指标

**Files:**
- Modify: `commlab/metrics/ber.py`
- Create: `commlab/metrics/ser.py`
- Create: `commlab/metrics/evm.py`
- Modify: `commlab/metrics/__init__.py`
- Modify: `tests/test_metrics.py`

- [ ] **Step 1: 强化 BER 测试**

覆盖：

- 完全相同 bits 返回 `0.0`
- 完全相反 bits 返回 `1.0`
- 已知 2/4 错误返回 `0.5`
- 长度不一致抛 `ValueError`
- 空数组抛 `ValueError`
- 非一维数组抛 `ValueError`
- 非 `0/1` bits 抛 `ValueError`

- [ ] **Step 2: 新增 SER 测试**

覆盖：

- 完全相同 symbols 返回 `0.0`
- 已知 1/4 symbol 错误返回 `0.25`
- 长度不一致抛 `ValueError`
- 空数组抛 `ValueError`
- 非一维数组抛 `ValueError`

- [ ] **Step 3: 新增 EVM 测试**

覆盖：

- 完全相同 symbols 返回 `0.0`
- 简单已知输入的 RMS EVM 结果与公式一致
- 长度不一致抛 `ValueError`
- 空数组抛 `ValueError`
- 非一维数组抛 `ValueError`
- reference 平均功率为 `0` 时抛 `ValueError`

- [ ] **Step 4: 最小实现 BER 校验**

在 `bit_error_rate` 内补齐：

- 一维校验
- 空数组校验保留
- 长度一致校验保留
- 二进制值校验

- [ ] **Step 5: 实现 `symbol_error_rate`**

新增公开函数：

```python
def symbol_error_rate(tx_symbols: np.ndarray, rx_symbols: np.ndarray) -> float:
    ...
```

`symbol_error_rate` is intended for discrete symbol decisions or discrete symbol labels, not noisy floating-point constellation samples.

保持当前 MVP 简单实现即可，不引入 tolerance 参数：

```python
np.mean(tx_symbols != rx_symbols)
```

- [ ] **Step 6: 实现 `evm_rms`**

新增公开函数：

```python
def evm_rms(reference: np.ndarray, measured: np.ndarray) -> float:
    ...
```

计算方式：

```text
sqrt(mean(abs(measured - reference) ** 2) / mean(abs(reference) ** 2))
```

- [ ] **Step 7: 更新公开导出**

在 `commlab/metrics/__init__.py` 导出：

- `bit_error_rate`
- `symbol_error_rate`
- `evm_rms`

- [ ] **Step 8: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_metrics.py -q
```

Expected: 指标相关测试全部通过。

## Task 5: 完成单次数字链路闭环

**Files:**
- Modify: `commlab/simulation/digital_link.py`
- Verify: `commlab/simulation/__init__.py`
- Modify: `examples/qpsk_awgn.py`
- Modify: `tests/test_simulation.py`

- [ ] **Step 1: 更新单次链路返回字段测试**

`simulate_digital_link` 返回 dict 必须包含：

- `tx_bits`
- `rx_bits`
- `tx_symbols`
- `rx_symbols`
- `ber`
- `evm`
- `metadata`

`metadata` 必须包含：

- `modulation`
- `channel`
- `snr_db`
- `requested_num_bits`
- `num_bits`
- `seed`

含义：

- `requested_num_bits` 是用户传入的原始 bit 数。
- `num_bits` 是实际发送 bit 数。
- 如果用户传入的 `num_bits` 不是 `bits_per_symbol` 的倍数，实际发送 bit 数会向下修正。
- metadata 中必须同时保存原始请求值和实际发送值。

示例：

```python
metadata = {
    "modulation": "QPSK",
    "channel": "AWGN",
    "snr_db": 8,
    "requested_num_bits": 999,
    "num_bits": 998,
    "seed": 1,
}
```

- [ ] **Step 2: 更新支持调制方式测试**

参数化覆盖：

- `BPSK`
- `QPSK`
- `16QAM`

Expected: 三种调制都能运行，`tx_bits.shape == rx_bits.shape`，`tx_symbols.shape == rx_symbols.shape`。

- [ ] **Step 3: 更新 `num_bits` 修正策略测试**

按需求改变现有 QPSK 奇数 bit 行为：

- `simulate_digital_link("QPSK", "AWGN", snr_db=8, num_bits=999, seed=1)` 不再抛错
- 实际 `tx_bits` 长度为 `998`
- `metadata["requested_num_bits"] == 999`
- `metadata["num_bits"] == 998`

同时测试：

- `num_bits <= 0` 抛 `ValueError`
- 修正后小于 `bits_per_symbol` 抛 `ValueError`

- [ ] **Step 4: 保留错误 modulation/channel 测试**

覆盖：

- `modulation="64QAM"` 抛 `ValueError`
- `channel="Rayleigh"` 抛 `ValueError`

本轮不实现 Rayleigh。

- [ ] **Step 5: 补充 BER/EVM 和复现测试**

覆盖：

- 高 SNR 的 BER 低于低 SNR
- 相同 seed 时 `tx_bits`、`rx_symbols`、`ber`、`evm` 可复现
- `evm >= 0.0`

- [ ] **Step 6: 实现调制器注册和显示名**

在 `digital_link.py` 内集中处理：

- `"BPSK" -> BPSKModulator(), "BPSK"`
- `"QPSK" -> QPSKModulator(), "QPSK"`
- `"16QAM" -> QAM16Modulator(), "16QAM"`

不要再用类名字符串替换推导 metadata，避免 `QAM16Modulator` 被显示成 `QAM16`。

- [ ] **Step 7: 实现 `num_bits` 向下修正**

策略：

- `num_bits` 必须是正整数
- 如果不是 `bits_per_symbol` 的倍数，向下修正到最近倍数
- 修正后小于 `bits_per_symbol` 抛 `ValueError`
- docstring 中明确说明 metadata 中 `requested_num_bits` 是用户请求 bit 数，`num_bits` 是实际发送 bit 数

- [ ] **Step 8: 接入 EVM**

For AWGN only, compute EVM between tx_symbols and rx_symbols.
When adding fading channels later, EVM should be computed after equalization.
Do not implement Rayleigh, equalization, or fading-related logic in this plan.

在链路中调用：

```python
from commlab.metrics import bit_error_rate, evm_rms
```

并计算：

```text
ber = bit_error_rate(tx_bits, rx_bits)
evm = evm_rms(tx_symbols, rx_symbols)
```

- [ ] **Step 9: 更新 `examples/qpsk_awgn.py`**

示例输出包含：

- modulation
- channel
- snr_db
- num_bits
- seed
- BER
- EVM

- [ ] **Step 10: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_simulation.py -q
.venv\Scripts\python.exe examples/qpsk_awgn.py
```

Expected:

- 仿真测试全部通过
- 示例打印 QPSK + AWGN 的参数、BER 和 EVM

## Task 6: 完成 BER 曲线仿真和示例

**Files:**
- Modify: `commlab/simulation/digital_link.py`
- Create: `examples/ber_curve_awgn.py`
- Modify: `tests/test_simulation.py`

- [ ] **Step 1: 更新 BER 曲线返回字段测试**

目标返回字段：

- `snr_db_list`
- `ber_list`
- `metadata`

为了保持现有调用稳定，执行时同时保留兼容别名：

- `snr_db` 指向同一组 SNR 列表
- `ber` 指向同一组 BER 列表

这样现有 `app/streamlit_app.py` 和旧测试不会在同一阶段被无谓打断。

- [ ] **Step 2: 补充 BER 曲线输入校验测试**

覆盖：

- `snr_db_list=[]` 抛 `ValueError`
- `snr_db_list` 包含 `np.inf`、`-np.inf` 或 `np.nan` 抛 `ValueError`
- `ber_list` 长度与 `snr_db_list` 等长

- [ ] **Step 3: 补充多 SNR 行为测试**

使用固定 seed 和较大 `num_bits`，断言高 SNR BER 明显低于低 SNR BER。

- [ ] **Step 4: 实现曲线仿真校验和 metadata**

`simulate_ber_curve` 行为：

- 每个 SNR 点调用 `simulate_digital_link`
- 如果 `seed is not None`，第 `index` 个点使用 `seed + index`
- metadata 包含 `modulation`、`channel`、`requested_num_bits`、`num_bits`、`seed`
- `requested_num_bits` 是用户传入的原始 bit 数
- `num_bits` 是 `simulate_digital_link` 实际使用的 bit 数
- 如果 `num_bits` 因 `bits_per_symbol` 向下修正，BER 曲线 metadata 也要反映这个行为
- 返回 `snr_db_list` 和 `ber_list`
- 保留 `snr_db` 和 `ber` 兼容别名

- [ ] **Step 5: 新增 `examples/ber_curve_awgn.py`**

示例固定参数：

- `modulation="QPSK"`
- `channel="AWGN"`
- `snr_db_list=[-2, 0, 2, 4, 6, 8, 10]`
- `num_bits=20_000`
- `seed=20260524`

输出每个 SNR 点的 BER。

- [ ] **Step 6: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_simulation.py -q
.venv\Scripts\python.exe examples/ber_curve_awgn.py
```

Expected:

- 仿真测试全部通过
- 示例逐行打印多个 SNR 点和 BER

## Task 7: 完成 Plotly 可视化模块

**Files:**
- Modify: `commlab/visualization/constellation.py`
- Modify: `commlab/visualization/ber_curve.py`
- Create: `commlab/visualization/waveform.py`
- Modify: `commlab/visualization/__init__.py`
- Modify: `tests/test_visualization.py`

- [ ] **Step 1: 补强星座图测试**

覆盖：

- 返回 `go.Figure`
- 第一个 trace 是 scatter
- x 数据等于 `np.real(symbols)`
- y 数据等于 `np.imag(symbols)`
- 空输入抛 `ValueError`

- [ ] **Step 2: 补强 BER 曲线测试**

覆盖：

- 返回 `go.Figure`
- y-axis 是 log
- x 数据与输入 SNR 一致
- y 数据与输入 BER 一致，但 BER 为 `0` 时为了 log-scale 显示替换为 `1e-12`
- 空 SNR 列表抛 `ValueError`
- 空 BER 列表抛 `ValueError`
- SNR 和 BER 长度不一致抛 `ValueError`
- BER 包含负数时抛 `ValueError`

- [ ] **Step 3: 新增 waveform 测试**

覆盖：

- real 输入返回 `go.Figure` 且只有一条 real trace
- complex 输入返回 `go.Figure` 且有 real 和 imaginary 两条 trace
- 空输入抛 `ValueError`
- 非一维输入抛 `ValueError`

- [ ] **Step 4: 实现可视化输入校验**

规则：

- 星座图输入必须非空
- BER 曲线输入必须非空且长度一致
- For BER log-scale plotting, BER values must be non-negative.
- If a BER value is `0`, replace it with a small display floor such as `1e-12` for plotting only.
- The original BER values should remain unchanged in simulation outputs.
- 波形输入必须是一维且非空

- [ ] **Step 5: 实现 `plot_waveform`**

新增公开函数：

```python
def plot_waveform(x: np.ndarray, title: str = "Waveform") -> go.Figure:
    ...
```

行为：

- 横轴为 sample index
- real 输入展示 real part
- complex 输入展示 real part 和 imaginary part
- 不调用 Streamlit

- [ ] **Step 6: 更新导出**

`commlab/visualization/__init__.py` 导出：

- `plot_constellation`
- `plot_ber_curve`
- `plot_waveform`

- [ ] **Step 7: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest tests/test_visualization.py -q
```

Expected: 可视化测试全部通过。

## Task 8: 完成 Streamlit 本地 Demo 和 README

**Files:**
- Modify: `app/streamlit_app.py`
- Modify: `README.md`

- [ ] **Step 1: 更新 Sidebar 参数**

Sidebar 提供：

- modulation: `BPSK` / `QPSK` / `16QAM`
- channel: `AWGN`
- snr_db: slider，范围 `-5` 到 `30` dB，默认 `10`
- num_bits: number input 或 slider，默认 `10_000`
- seed: number input，默认 `20260524`
- ber_curve_snr_min
- ber_curve_snr_max
- ber_curve_points
- Run Simulation button

- [ ] **Step 2: 更新主区域展示**

主区域包含：

- 标题：`CommLab Lite：数字调制与 AWGN 信道可视化`
- 参数摘要
- 指标卡片：BER、EVM
- 接收星座图
- BER vs SNR 曲线
- 接收信号时域波形
- 简短解释文本
- 核心使用代码片段
- BER 曲线 CSV 下载按钮

- [ ] **Step 3: 保持算法边界**

`app/streamlit_app.py` 只调用：

- `simulate_digital_link`
- `simulate_ber_curve`
- `plot_constellation`
- `plot_ber_curve`
- `plot_waveform`

不得在 Streamlit 页面中直接写调制、信道、BER 或 EVM 算法细节。

- [ ] **Step 4: 增加友好异常处理**

对仿真调用使用 `try/except ValueError`：

- `ValueError` 用 `st.error` 展示中文错误
- 其他异常不吞掉，保持开发期可见

- [ ] **Step 5: 增加运行体验**

使用：

- `st.spinner` 包裹仿真过程
- `st.plotly_chart(..., use_container_width=True)` 展示图表
- `st.download_button` 导出 BER 曲线 CSV

- [ ] **Step 6: 更新 README**

README 增加或修正：

- 安装依赖
- 测试命令
- 示例脚本命令
- Streamlit 运行命令
- 当前支持功能：BPSK/QPSK/16QAM、AWGN、BER、SER、EVM、星座图、BER 曲线、波形、Streamlit demo
- 当前限制：只支持 AWGN，不支持 Rayleigh/OFDM/MIMO

- [ ] **Step 7: 阶段验证**

Run:

```bash
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe examples/qpsk_awgn.py
.venv\Scripts\python.exe examples/ber_curve_awgn.py
.venv\Scripts\python.exe -m py_compile app/streamlit_app.py
```

Expected:

- 全量测试通过
- 两个示例脚本能运行并打印结果
- `app/streamlit_app.py` 可以通过 Python 语法编译检查

Streamlit run is a manual verification step. Do not leave the server running indefinitely.
If running in an agent environment, start it only when manual UI verification is requested, then stop it with Ctrl+C after confirming startup.

Manual UI verification command:

```bash
.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
```

Expected manual result: Streamlit 页面可打开并运行 QPSK + AWGN 默认仿真。

## Task 9: 最终质量门

**Files:**
- Verify: all changed files

- [ ] **Step 1: 运行全量测试**

Run:

```bash
.venv\Scripts\python.exe -m pytest -q
```

Expected: 全部通过。

- [ ] **Step 2: 运行 lint 和格式检查**

Run:

```bash
.venv\Scripts\python.exe -m ruff check .
.venv\Scripts\python.exe -m ruff format --check .
```

Expected: 无 lint error，且格式检查通过。

If `ruff format --check` fails, run:

```bash
.venv\Scripts\python.exe -m ruff format .
```

Then rerun:

```bash
.venv\Scripts\python.exe -m ruff check .
.venv\Scripts\python.exe -m ruff format --check .
```

要求最终 `ruff check` 和 `ruff format --check` 都通过。

- [ ] **Step 3: 运行示例脚本**

Run:

```bash
.venv\Scripts\python.exe examples/qpsk_awgn.py
.venv\Scripts\python.exe examples/ber_curve_awgn.py
```

Expected:

- `qpsk_awgn.py` 打印参数、BER、EVM
- `ber_curve_awgn.py` 打印多个 SNR 点的 BER

- [ ] **Step 4: 检查并人工运行 Streamlit Demo**

Automatic check:

```bash
.venv\Scripts\python.exe -m py_compile app/streamlit_app.py
```

Expected: `app/streamlit_app.py` 可以通过 Python 语法编译检查。

Streamlit run is a manual verification step. Do not leave the server running indefinitely.
If running in an agent environment, start it only when manual UI verification is requested, then stop it with Ctrl+C after confirming startup.

Manual UI verification command:

```bash
.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
```

Expected manual result:

- 页面显示 BPSK/QPSK/16QAM 选择
- 可设置 SNR、bit 数和 seed
- 可看到星座图、BER、EVM、BER 曲线、波形
- 可下载 BER 曲线 CSV

- [ ] **Step 5: 输出最终总结**

最终总结包含：

- 修改了哪些文件
- 实现了哪些功能
- 如何运行测试
- 如何运行示例
- 如何运行 Streamlit Demo
- 当前限制
- 下一步建议

---

## 明确不做

- 不实现 Rayleigh、OFDM、同步、信道估计、MIMO、SDR/IQ 文件分析。
- 不添加登录、数据库、云部署、支付或远程服务。
- 不引入新的重型依赖。
- 不一次性重构项目结构。
- 不把算法逻辑写进 Streamlit 页面。

## 风险和决策

- `simulate_digital_link` 的 `num_bits` 行为会从“不是 bits_per_symbol 倍数就抛错”改为“向下修正”。这是用户附件中的明确要求，需要同步更新旧测试。
- `simulate_ber_curve` 目标字段是 `snr_db_list` 和 `ber_list`；为减少破坏，建议同时保留旧字段 `snr_db` 和 `ber` 作为兼容别名。
- `QAM16Modulator` 的 4 bit 分组顺序固定为 `[i0, i1, q0, q1]`。测试、实现、文档必须保持一致。
- 当前裸 `pytest` 环境不可作为质量门；执行时使用 `.venv\Scripts\python.exe -m pytest -q`，或先激活 `.venv` 后运行 `pytest -q`。
