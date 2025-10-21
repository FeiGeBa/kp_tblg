"""Plot a quadratic function using matplotlib."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

try:
    import numpy as np
except ModuleNotFoundError as exc:  # pragma: no cover - import guard
    raise SystemExit(
        "numpy is required to run this script. Install it via 'pip install numpy'."
    ) from exc

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ModuleNotFoundError as exc:  # pragma: no cover - import guard
    raise SystemExit(
        "matplotlib is required to run this script. Install it via 'pip install matplotlib'."
    ) from exc


DEFAULT_OUTPUT = Path("quadratic_plot.png")


def plot_quadratic(
    a: float,
    b: float,
    c: float,
    x_min: float = -10.0,
    x_max: float = 10.0,
    output_path: Optional[Path] = DEFAULT_OUTPUT,
) -> Path:
    """Plot the quadratic function y = ax^2 + bx + c and save the figure.

    Args:
        a: Quadratic coefficient.
        b: Linear coefficient.
        c: Constant term.
        x_min: Minimum x-value for plotting.
        x_max: Maximum x-value for plotting.
        output_path: Path to save the generated figure. If ``None`` the plot is not saved.

    Returns:
        The path where the figure was saved.
    """
    if x_min >= x_max:
        raise ValueError("x_min must be smaller than x_max")

    x = np.linspace(x_min, x_max, 400)
    y = a * x ** 2 + b * x + c

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label=f"$y={a}x^2+{b}x+{c}$")
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.title("Quadratic Function")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    if output_path is not None:
        output_path = Path(output_path)
        plt.savefig(output_path)
    plt.close()

    return output_path if output_path is not None else Path()


if __name__ == "__main__":
    saved_path = plot_quadratic(1.0, 0.0, 0.0)
    print(f"Saved plot to {saved_path}")
