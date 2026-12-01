"""Generate the manuscript's schematic and exact-formula comparison figure."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
VERMILLION = "#D55E00"
INK = "#222222"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.edgecolor": "#666666",
        "axes.labelcolor": INK,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
    }
)


def make_argument_map() -> None:
    fig, ax = plt.subplots(figsize=(6.45, 2.55))
    ax.set_xlim(0, 6.45)
    ax.set_ylim(0, 2.55)
    ax.axis("off")

    boxes = [
        (0.06, BLUE, "Physical model", "On-site Holstein\npair correlation"),
        (1.67, ORANGE, "Positive histories", "Oscillator factor\nat most one"),
        (3.28, GREEN, "Edge supports", "Each active bridge\nuses at least two hops"),
        (4.89, VERMILLION, "Dimensional bounds", "Colours, bond traces\nand rooted counts"),
    ]
    width, height, bottom = 1.48, 1.12, 1.22
    for x, color, heading, body in boxes:
        patch = FancyBboxPatch(
            (x, bottom),
            width,
            height,
            boxstyle="round,pad=0.035,rounding_size=0.06",
            facecolor="#FFFFFF",
            edgecolor=color,
            linewidth=1.6,
        )
        ax.add_patch(patch)
        ax.text(
            x + width / 2,
            bottom + height * 0.70,
            heading,
            ha="center",
            va="center",
            fontsize=6.8,
            fontweight="bold",
            color=color,
        )
        ax.text(
            x + width / 2,
            bottom + height * 0.34,
            body,
            ha="center",
            va="center",
            fontsize=7.2,
            linespacing=1.25,
        )

    for x in (1.56, 3.17, 4.78):
        ax.annotate(
            "",
            xy=(x + 0.10, bottom + height / 2),
            xytext=(x, bottom + height / 2),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.1},
        )

    ax.text(
        3.225,
        0.72,
        "Kotecky-Preiss criterion",
        ha="center",
        va="center",
        fontsize=8.0,
        fontweight="bold",
        color=BLUE,
    )
    ax.annotate(
        "",
        xy=(4.29, 0.72),
        xytext=(boxes[-1][0] + width / 2, bottom - 0.035),
        arrowprops={
            "arrowstyle": "-|>",
            "connectionstyle": "angle,angleA=90,angleB=0,rad=4",
            "color": INK,
            "lw": 1.1,
            "shrinkA": 0,
        },
    )
    ax.annotate(
        "",
        xy=(3.225, 0.38),
        xytext=(3.225, 0.54),
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.1},
    )
    ax.text(
        3.225,
        0.20,
        "Exponential decay for the stated pair correlator and scope",
        ha="center",
        va="center",
        fontsize=7.7,
        color=INK,
    )
    fig.savefig(OUT / "argument-map.pdf", bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)


def make_dimension_ceilings() -> None:
    dimensions = list(range(1, 9))
    all_sizes = [5750 * d**3 for d in dimensions]
    even_sizes = [4600 * d**3 for d in dimensions]
    earlier_dimensions = range(3, 9)
    earlier_all_sizes = [442368 * d**2 * (d + 1) ** 2 for d in earlier_dimensions]

    fig, ax = plt.subplots(figsize=(8.0, 4.65))
    ax.plot(
        dimensions,
        all_sizes,
        linestyle="none",
        marker="o",
        markersize=6.0,
        color=BLUE,
        label=r"General-dimensional, all sizes: $5750d^3$",
    )
    ax.plot(
        dimensions,
        even_sizes,
        linestyle="none",
        marker="s",
        markersize=5.7,
        color=VERMILLION,
        label=r"General-dimensional, even sizes: $4600d^3$",
    )
    ax.plot(
        earlier_dimensions,
        earlier_all_sizes,
        linestyle="none",
        marker="^",
        markersize=6.2,
        color=GREEN,
        label=r"Earlier, all sizes ($d\geq3$): $442368d^2(d+1)^2$",
    )
    ax.set_yscale("log")
    ax.set_xlim(0.65, 8.35)
    ax.set_ylim(3e3, 4e9)
    ax.set_xticks(dimensions)
    ax.set_xlabel(r"Dimension $d$ (integer)")
    ax.set_ylabel(r"Ceiling coefficient $C$")
    ax.set_title("Exact strong-coupling ceiling constants")
    ax.grid(axis="y", which="major", color="#D8D8D8", linewidth=0.7)
    ax.grid(axis="y", which="minor", color="#EEEEEE", linewidth=0.45)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="upper left", fontsize=8.2)
    fig.tight_layout(pad=0.8)
    fig.savefig(OUT / "dimension-ceilings.pdf", bbox_inches="tight")
    fig.savefig(OUT / "dimension-ceilings.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_argument_map()
    make_dimension_ceilings()
