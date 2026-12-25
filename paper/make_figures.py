"""Figures from the pinned runs of 2026-12-02 (runs.json) and out/analysis/paper_numbers.json (reanalysis.py).
No device access. Writes figs/fig{0..4}_*.pdf and .png (fig0 is the pulse-sequence schematic).

    cd qolab-start && .venv/bin/python ../final_project_tests/paper/reanalysis.py
    cd qolab-start && .venv/bin/python ../final_project_tests/paper/make_figures.py
"""
import json, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiments"))
import common
import trace_common as tc

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIGS = HERE / "figs"
FIGS.mkdir(exist_ok=True)
RUNS = {k: common.OUT / v for k, v in json.loads((HERE / "runs.json").read_text()).items()}
NUM = json.loads((common.OUT / "analysis" / "paper_numbers.json").read_text())
W = 6.9                                   # text width in inches
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
DIVERGING = ["#1757ac", "#338ced", "#84b9f3", "#8c8c8c", "#f08b8b", "#ec4647", "#a8292a"]
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "lines.linewidth": 1.5,
                     "lines.markersize": 4, "errorbar.capsize": 1.5, "legend.frameon": False, "savefig.bbox": "tight",
                     "axes.spines.top": False, "axes.spines.right": False})


def report(k):
    return json.loads((RUNS[k] / "report.json").read_text())


def raw(k):
    return np.load(RUNS[k] / "raw.npz", allow_pickle=True)


def label(ax, s):
    ax.text(-0.18, 1.02, s, transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom")


def save(fig, name, pdf=True):
    if pdf:
        fig.savefig(FIGS / f"{name}.pdf")
    fig.savefig(FIGS / f"{name}.png", dpi=200); plt.close(fig)


def fig0():
    """Pulse sequences, not to scale. One axes over the whole figure; x unit = 0.1 inch."""
    from matplotlib.patches import Rectangle
    READ, RULE, FS = "#8c8c8c", "#c2c2c2", 6.3
    YQ, YR = 1.35, 0.25                                       # qubit and resonator lines
    fig = plt.figure(figsize=(W, 1.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 69); ax.set_ylim(-0.3, 2.45); ax.axis("off")

    def box(x0, x1, y, h, label, color, dashed=False):
        ax.add_patch(Rectangle((x0, y), x1 - x0, h, facecolor="none" if dashed else color, edgecolor=color, lw=0.9,
                               ls=(0, (2, 1.5)) if dashed else "-", zorder=2))
        if label:
            ax.text((x0 + x1) / 2, y + h / 2, label, ha="center", va="center", fontsize=FS,
                    color=color if dashed else "white", zorder=3)

    def gap(x0, x1, y, label):
        ax.annotate("", xy=(x1, y), xytext=(x0, y),
                    arrowprops=dict(arrowstyle="<->", lw=0.6, color=INK2, shrinkA=0, shrinkB=0))
        ax.text((x0 + x1) / 2, y + 0.07, label, ha="center", va="bottom", fontsize=FS, color=INK2)

    def rows(x0, x1, title):
        for y in (YQ, YR):
            ax.plot([x0, x1], [y, y], color=RULE, lw=0.8, zorder=0)
        ax.text(x0, 2.42, title, ha="left", va="top", fontsize=7, color=INK)

    ax.text(6.3, YQ + 0.12, "qubit", ha="right", va="center", fontsize=FS, color=INK2)
    ax.text(6.3, YR + 0.12, "resonator", ha="right", va="center", fontsize=FS, color=INK2)
    rows(7, 29.5, "(a) Thresholds, residual, spectroscopy")          # stimulation sequence
    box(7.5, 9.7, YQ, 0.5, "$\\pi$", BLUE, dashed=True)
    box(10.2, 17.6, YR, 0.8, "pulse $a$, $\\Delta$", ORANGE)
    gap(17.6, 23.8, YR + 0.22, "wait $t\\geq3\\,\\mu$s")
    box(21.3, 23.5, YQ, 0.5, "$\\pi$", BLUE, dashed=True)
    box(23.8, 29.3, YR, 0.36, "readout", READ)
    ax.text(26.55, YR - 0.06, "or weak probe at $f$", ha="center", va="top", fontsize=5.8, color=INK2)
    rows(31.5, 50.5, "(b) Photon-number calibration")                # ac-Stark Ramsey
    box(31.8, 34.3, YQ, 0.5, "$x_{90}$", BLUE)
    box(34.6, 39.1, YR, 0.36, "pulse $a$", ORANGE)
    gap(39.1, 42.0, YR + 0.22, "3 $\\mu$s")
    box(42.0, 45.6, YQ, 0.5, "$x_{90}(\\varphi)$", BLUE)
    box(45.8, 50.4, YR, 0.36, "readout", READ)
    rows(52.5, 69, "(c) Prepared $|f\\rangle$")                      # f decay
    box(52.8, 55.3, YQ, 0.5, "$\\pi_{ge}$", BLUE)
    box(55.5, 58.0, YQ, 0.5, "$\\pi_{ef}$", AQUA)
    gap(58.0, 61.6, YQ + 0.25, "wait $t$")
    box(61.6, 63.6, YQ, 0.5, "", BLUE, dashed=True)
    ax.text(62.6, YQ - 0.08, "none, $\\pi_{ge}$, or $\\pi_{ef}\\pi_{ge}$", ha="center", va="top", fontsize=5.8, color=BLUE)
    box(63.8, 68.8, YR, 0.36, "readout", READ)
    fig.savefig(FIGS / "fig0_sequence.pdf", bbox_inches=None); fig.savefig(FIGS / "fig0_sequence.png", dpi=200, bbox_inches=None)
    plt.close(fig)


def fig1():
    r1, d1 = report("calib"), raw("calib")
    amps = np.array(r1["snr_vs_power"]["amps"])
    I = np.reshape(d1["snr_I"], (-1, len(amps), 2)); Q = np.reshape(d1["snr_Q"], (-1, len(amps), 2))
    n = I.shape[0]
    rng = np.random.default_rng(0)
    mad = lambda v: 1.4826 * np.median(np.abs(v - np.median(v)))

    def snr_fid(zg, ze):
        u = ze.mean() - zg.mean(); u /= abs(u)
        xg, xe = (zg * np.conj(u)).real, (ze * np.conj(u)).real
        t = common.balanced_threshold(xg, xe)
        return abs(np.median(xe) - np.median(xg)) / (0.5 * (mad(xg) + mad(xe))), 1 - 0.5 * (np.mean(xg > t) + np.mean(xe <= t))
    vals, errs = [], []
    for k in range(len(amps)):
        zg, ze = I[:, k, 0] + 1j * Q[:, k, 0], I[:, k, 1] + 1j * Q[:, k, 1]
        vals.append(snr_fid(zg, ze))
        errs.append(np.std([snr_fid(zg[rng.integers(0, n, n)], ze[rng.integers(0, n, n)]) for _ in range(200)], axis=0))
    vals, errs = np.array(vals), np.array(errs)
    fig, ax = plt.subplots(1, 3, figsize=(W, 1.7))
    ax[0].errorbar(amps, vals[:, 0], yerr=errs[:, 0], fmt="o-", color=BLUE)
    lin = vals[2, 0] / amps[2]
    ax[0].plot([0, 1.6], [0, 1.6 * lin], ":", color=INK2, lw=1, label="$\\propto a$")
    ax[0].set_xlabel("readout amplitude $a$"); ax[0].set_ylabel("SNR"); ax[0].legend(loc="upper right")
    ax[1].errorbar(amps, vals[:, 1], yerr=errs[:, 1], fmt="o-", color=BLUE)
    ax[1].set_xlabel("readout amplitude $a$"); ax[1].set_ylabel("assignment fidelity")
    for a_ in ax[:2]:
        a_.axvline(1, color=INK2, lw=0.8, ls=":")
    styles = {"long": (BLUE, "o", "2 $\\mu$s"), "short": (ORANGE, "s", "200 ns")}
    for key, (c, m, name) in styles.items():
        f = NUM["stark"]["per_length"][key]
        a2 = np.array(f["amps"]) ** 2
        ax[2].errorbar(a2, f["visibility"], yerr=f["err"], fmt=m, color=c, label=name)
        ax[2].plot(a2[1:], np.abs([complex(*x) for x in f["model"]]), "-", color=c, lw=1)
    ax[2].set_xscale("symlog", linthresh=1e-4); ax[2].set_xlabel("$a^2$"); ax[2].set_ylabel("Ramsey visibility $|r(a)|$")
    ax[2].legend(loc="lower left")
    for a_, s in zip(ax, "abc"):
        label(a_, s)
    fig.tight_layout(); save(fig, "fig1_power")


def fig2():
    r2 = report("thresholds")
    main = NUM["thresholds"]["0.25"]["floor_0.3"]
    eps1, kap, cg = (NUM["calibration"][k] for k in ("eps1", "kappa_mhz", "center_g_mhz"))
    d0 = main["fixed"]["center"]
    offsets, amps = np.array(r2["offsets"]), np.array(r2["amps"])
    rise = np.array(r2["e_like"])
    err = np.sqrt(np.clip((rise + r2["baseline"]) * (1 - rise - r2["baseline"]), 1e-4, None) / 200)
    fig, ax = plt.subplots(1, 3, figsize=(W, 1.82), gridspec_kw=dict(width_ratios=[1.25, 1.25, 0.85]))
    for j, x in enumerate(offsets):
        nbar = tc.photons(eps1 * amps, x - d0, kap, tc.STRONG_US)
        ax[0].errorbar(nbar, rise[j], yerr=err[j], fmt="o-", ms=2.5, lw=1, color=DIVERGING[j], label=f"{x - cg + 0.0:+.2f}".replace("-0.00", "0.00"))
    ax[0].set_xscale("log"); ax[0].set_xlim(2.5, 6e4); ax[0].axhline(0.25, color=INK2, lw=0.8, ls=":")
    ax[0].axvline(NUM["n_crit"], color=INK2, lw=0.8, ls="--"); ax[0].text(NUM["n_crit"] * 1.12, 0.62, "$n_\\mathrm{crit}$", color=INK2, fontsize=7)
    ax[0].set_xlabel("peak $\\bar n$ (linear response)"); ax[0].set_ylabel("excess excited fraction")
    ax[0].legend(title="$\\Delta-\\Delta_g$ (MHz)", title_fontsize=6, ncol=1, loc="upper left", fontsize=5.8, handlelength=1.2, labelspacing=0.25, frameon=True, facecolor="white", edgecolor="none", framealpha=1, borderpad=0.25).set_zorder(5)
    xs, ys, es = (np.array(v) for v in zip(*NUM["thresholds"]["0.25"]["points"]))
    ax[1].errorbar(xs - cg, ys, yerr=es, fmt="o", color=INK, ms=3.5, label="measured", zorder=3)
    xx = np.linspace(offsets.min() - 0.05, offsets.max() + 0.05, 300)
    f1 = main["fixed"]
    ax[1].plot(xx - cg, f1["y0_db"] + tc.drive_db(xx, f1["center"], kap, tc.STRONG_US), color=BLUE, label="same peak $\\bar n$")
    flat = np.sum(ys / es ** 2) / np.sum(1 / es ** 2)
    ax[1].axhline(flat, color=ORANGE, ls=":", label="frequency independent")
    ax[1].axvline(0 - cg, color=INK2, lw=0.8, ls=":"); ax[1].text(-cg + 0.02, 2.4, "readout", color=INK2, fontsize=7)
    ax[1].set_xlabel("$\\Delta-\\Delta_g$ (MHz)"); ax[1].set_ylabel("$20\\log_{10}a_\\mathrm{th}$ (dB)")
    ax[1].legend(loc="upper center", fontsize=6.5); ax[1].set_ylim(2, 19)
    n_list, sh, she = [], [], []
    for lv in ("0.1", "0.25", "0.5"):
        e = NUM["thresholds"][lv]["floor_0.3"]
        n_list.append(e["n_th_fixed"]); sh.append(e["shift_from_g"]); she.append(e["shift_err"])
    nn = np.linspace(0, 2500, 50)
    ax[2].errorbar(n_list, sh, yerr=she, fmt="o", color=INK, ms=3.5)
    ax[2].plot(nn, NUM["kerr_mhz_per_photon"] * nn, "-", color=BLUE, lw=1.2, label="$K\\bar n$")
    pc = NUM["pull_curve"]
    ax[2].plot(pc["n"], pc["pull_median"], "--", color=AQUA, lw=1.2, label="full transmon")
    for x_, y_, e_, s_ in zip(n_list, sh, she, ("0.1", "0.25", "0.5")):
        ax[2].annotate(s_, (x_, y_ + e_), textcoords="offset points", xytext=(0, 2), fontsize=6, color=INK2, ha="center", va="bottom")
    ax[2].set_xlabel("$n_\\mathrm{th}$"); ax[2].set_ylabel("$\\Delta_0-\\Delta_g$ (MHz)"); ax[2].legend(loc="upper right", fontsize=6.2, handlelength=1.6)
    ax[2].set_xlim(0, 2500); ax[2].set_ylim(-0.42, 0.06)
    for a_, s in zip(ax, "abc"):
        label(a_, s)
    fig.tight_layout(); save(fig, "fig2_thresholds")


def fig3():
    r3 = report("residual")
    t = np.array(r3["delays_us"]); tt = np.geomspace(t[0], t[-1], 300)
    A = r3["amps"]
    fig, ax = plt.subplots(1, len(A) + 1, figsize=(W, 1.95), sharey=True)
    for a_, a in zip(ax, A):
        e = r3["per_amp"][str(a)]
        fit = NUM["residual"]["per_amp"][str(a)]["fits_S"]
        c, d = fit["cascade"], fit["dark"]
        a_.errorbar(t, e["p_h"], yerr=e["err_h"], fmt="o", color=BLUE, ms=3, label="$p_{>e}$")
        a_.errorbar(t, e["p_e"], yerr=e["err_e"], fmt="s", color=ORANGE, ms=3, label="$p_e$")
        p = tc.cascade_populations(tt, c["j"], c["T1"])
        a_.plot(tt, c["R0"] * p[2:].sum(axis=0), "--", color=BLUE, lw=1, label="cascade, $p_{>e}$")
        a_.plot(tt, c["R0"] * p[1], "--", color=ORANGE, lw=1, label="cascade, $p_e$")
        a_.plot(tt, d["R0"] * np.exp(-tt / d["tau_us"]), "-", color=AQUA, lw=1, label="$\\pi$-immune level")
        if a == A[-1]:                                                 # the cascade with a spread of starting levels, same T1
            m = NUM["any_start"]["Q6"]["ladder"]["curve"]
            a_.plot(m["t_us"], m["p_above_e"], ":", color=BLUE, lw=1.2)
            a_.plot(m["t_us"], m["p_e"], ":", color=ORANGE, lw=1.2)
            dotted, = a_.plot([], [], ":", color=INK2, lw=1.2)
            a_.legend([dotted], ["cascade, several\nstarting levels"], loc="upper right", fontsize=5.5, borderaxespad=0.1, handlelength=1.6)
        a_.set_xscale("log"); a_.set_xlabel("$t$ ($\\mu$s)")
        a_.set_title(f"$a$ = {a:.2g}", fontsize=7)
    ax[0].set_ylabel("population"); ax[0].set_ylim(-0.15, 1.12)
    ax[0].legend(loc="upper right", fontsize=5.5, labelspacing=0.2, borderaxespad=0.2)
    fd = NUM["fdecay"]
    tf = np.array(fd["delays_us"]); pops = fd["populations"]; pc = fd["cascade_params"]
    tfine = np.geomspace(0.5, tf[-1], 300)
    import trace5_fdecay as t5
    names = t5.NAMES
    for k, (key, c, m) in enumerate((("p_f", "#6a4ce2", "^"), ("p_e", ORANGE, "s"))):
        idx = {"p_f": 2, "p_e": 1}[key]
        ax[-1].plot(np.maximum(tf, 0.5), pops[key], m, color=c, ms=3, label={"p_f": "$p_f$", "p_e": "$p_e$"}[key])
        ax[-1].plot(tfine, t5.model([pc[n] for n in names], tfine)[idx], "--", color=c, lw=1)
    ax[-1].set_xscale("log"); ax[-1].set_xlabel("$t$ ($\\mu$s)")
    ax[-1].set_title("prepared $|f\\rangle$", fontsize=7)
    ax[-1].legend(loc="upper right", fontsize=5.5)
    fig.tight_layout(); save(fig, "fig3_residual")


def fig4(height=2.15, fname="fig4_rivals", pdf=True):
    """Paper version by default; README version taller and PNG only."""
    r4, d4 = NUM["spectroscopy_fits"], raw("rivals")
    f = np.round(np.arange(-2.5, 1.501, 0.1), 3)
    z = np.reshape(d4["I"], (5, len(f))) + 1j * np.reshape(d4["Q"], (5, len(f)))
    ref = r4["ref_g"]; ff = np.linspace(f[0], f[-1], 400)
    cg = ref["center"]
    fig, ax = plt.subplots(1, 3, figsize=(W, height), sharey=True)
    for a_, (name, k) in zip(ax, (("after_10", 2), ("after_100", 3), ("after_300", 4))):
        e = r4["after"][name]; m, s = e["mixture"], e["shifted"]
        a_.plot(f - cg, np.abs(z[0]) * 1e3, ".", color="#8c8c8c", ms=3, label="$|g\\rangle$ reference")
        a_.plot(f - cg, np.abs(z[k]) * 1e3, "o", color=INK, ms=2.5, label="after the pulse")
        mix = (1 - m["p_e"] - m["p_x"]) * tc.notch_from(ref, ff) + m["p_e"] * tc.notch_from(ref, ff, center=r4["ref_e"]["center"]) \
            + m["p_x"] * tc.notch_from(ref, ff, center=m["f_x"])
        a_.plot(ff - cg, np.abs(mix) * 1e3, color=BLUE, lw=1.2, label="mixture of level populations")
        sh = tc.notch_from(ref, ff, center=s["center"], kappa=s["kappa"], depth=s["depth"])
        a_.plot(ff - cg, np.abs(sh) * 1e3, "--", color=ORANGE, lw=1.2, label="one shifted dip")
        a_.axvline(m["f_x"] - cg, color=BLUE, lw=0.6, ls=":")
        a_.set_title(f"{e['delay_us']} $\\mu$s after the pulse", fontsize=7, pad=4)   # chi^2 values are in the caption
        a_.set_xlabel("$f-f_g$ (MHz)")
    ax[0].set_ylabel("$|S|$ (a.u.)"); ax[0].set_ylim(0.09, 0.25)
    h_, l_ = ax[2].get_legend_handles_labels()
    fig.legend(h_, l_, loc="lower center", ncol=4, fontsize=6.5, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.1365 / height, 1, 1)); save(fig, fname, pdf)


if __name__ == "__main__":
    for f in (fig0, fig1, fig2, fig3, fig4):
        f()
    fig4(height=3.0, fname="fig4_rivals_tall", pdf=False)       # taller copy for the repository README
    print("written:", sorted(p.name for p in FIGS.glob("*.pdf")))
