from __future__ import annotations

import numpy as np
import plotly.graph_objects as go
import pytest

from commlab.visualization import plot_ber_curve, plot_constellation, plot_waveform


def test_plot_constellation_returns_plotly_figure() -> None:
    symbols = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) / np.sqrt(2)

    figure = plot_constellation(symbols, title="QPSK 星座图")

    assert isinstance(figure, go.Figure)
    assert figure.layout.title.text == "QPSK 星座图"
    assert figure.data[0].type == "scatter"
    assert list(figure.data[0].x) == list(np.real(symbols))
    assert list(figure.data[0].y) == list(np.imag(symbols))


def test_plot_constellation_rejects_empty_input() -> None:
    with pytest.raises(ValueError):
        plot_constellation(np.array([], dtype=np.complex128))


def test_plot_ber_curve_returns_log_scale_figure() -> None:
    snr_db = [-2, 0, 2, 4]
    ber = [0.2, 0.1, 0.03, 0.01]

    figure = plot_ber_curve(snr_db, ber, title="BER 曲线")

    assert isinstance(figure, go.Figure)
    assert figure.layout.title.text == "BER 曲线"
    assert figure.layout.yaxis.type == "log"
    assert list(figure.data[0].x) == snr_db
    assert list(figure.data[0].y) == ber


def test_plot_ber_curve_uses_display_floor_for_zero_ber() -> None:
    figure = plot_ber_curve([0, 4, 8], [0.1, 0.0, 0.01])

    assert list(figure.data[0].y) == [0.1, 1e-12, 0.01]


@pytest.mark.parametrize(
    ("snr_db", "ber"),
    [
        ([], []),
        ([0, 1], [0.1]),
        ([0], [-0.1]),
    ],
)
def test_plot_ber_curve_rejects_invalid_inputs(
    snr_db: list[float],
    ber: list[float],
) -> None:
    with pytest.raises(ValueError):
        plot_ber_curve(snr_db, ber)


def test_plot_waveform_returns_single_trace_for_real_input() -> None:
    x = np.array([0.0, 1.0, 0.5])

    figure = plot_waveform(x, title="Real waveform")

    assert isinstance(figure, go.Figure)
    assert figure.layout.title.text == "Real waveform"
    assert len(figure.data) == 1
    assert list(figure.data[0].y) == list(x)


def test_plot_waveform_returns_two_traces_for_complex_input() -> None:
    x = np.array([1 + 2j, 3 + 4j])

    figure = plot_waveform(x)

    assert isinstance(figure, go.Figure)
    assert len(figure.data) == 2
    assert list(figure.data[0].y) == [1, 3]
    assert list(figure.data[1].y) == [2, 4]


@pytest.mark.parametrize(
    "x",
    [
        np.array([]),
        np.array([[1, 2], [3, 4]]),
    ],
)
def test_plot_waveform_rejects_invalid_input(x: np.ndarray) -> None:
    with pytest.raises(ValueError):
        plot_waveform(x)
