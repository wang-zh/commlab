"""数字调制模块。"""

from commlab.modulation.base import Modulator
from commlab.modulation.bpsk import BPSKModulator
from commlab.modulation.qam import QAM16Modulator
from commlab.modulation.qpsk import QPSKModulator

__all__ = ["BPSKModulator", "Modulator", "QAM16Modulator", "QPSKModulator"]
