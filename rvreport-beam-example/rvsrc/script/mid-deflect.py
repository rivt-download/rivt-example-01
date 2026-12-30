"""Plot mid-span deflection of a simply supported beam with a UDL to a PNG."""

import matplotlib

matplotlib.use("Agg")  # write files without needing a display
import matplotlib.pyplot as plt

# initial values - can be overwritten in rivt file
spans_ft = list(range(10, 25))  # spans, ft
w_klf = 1.0  # uniform load, kip/ft
e_ksi = 29000.0  # modulus of elasticity, ksi (steel)
i_in4 = 301.0  # moment of inertia, in^4
png_file = "beam_deflection.png"


def midspan_deflection(ln, w, e, i):
    """mid-span deflection of simply supported beam with UDL

    Units must be consistent, e.g. in, kip/in, ksi, in^4 -> in

    ln (list): set of spans
    w (float): uniform load
    e (float): modulus of elasticity
    i (float): moment of inertia

    delta (list) : list of deflections
    """
    return [5 * w * x**4 / (384 * e * i) for x in ln]


def deflection():
    # convert to kip and inch units
    ln = [s * 12 for s in spans_ft]
    delta = midspan_deflection(ln, w_klf / 12, e_ksi, i_in4)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(spans_ft, delta, marker="o", markersize=4)
    ax.set_title(
        "Mid-span deflection, simply supported beam with UDL\n"
        f"w = {w_klf:g} kip/ft, E = {e_ksi:g} ksi, I = {i_in4:g} in$^4$"
    )
    ax.set_xlabel("Span (ft)")
    ax.set_ylabel("Deflection (in)")
    ax.set_ylim(bottom=0)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(png_file, dpi=150)
    plt.close(fig)
    print(f"Wrote {png_file}")
