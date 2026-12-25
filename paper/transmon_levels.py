"""Transmon levels and resonator pulls from the full cosine Hamiltonian, without the ladder approximation.

H = 4 E_C (n - n_g)^2 - E_J cos(phi) in the charge basis. E_J and E_C are fitted to the measured omega_q and alpha.
The coupling is g_kj = g <k|n|j> / <0|n|1>, and the resonator frequency with the transmon in level k is shifted by
second-order perturbation theory with the counter-rotating terms,

    S_k = sum_j |g_kj|^2 [1/(E_k - E_j + w_r) + 1/(E_k - E_j - w_r)],

so the level-k dip lies S_k - S_0 from f_g and the bare resonator -S_0 from f_g. g is set by the measured
2 chi = S_1 - S_0. Levels near the top of the well, and pairs whose transition comes close to w_r, depend on the offset
charge n_g, so every quantity is given over n_g in [0, 0.5]. Frequencies in MHz.

Resonator nonlinearity (pull_curve): the transmon and the resonator are diagonalised together in the rotating-wave
approximation, block by block in the excitation number, with g refitted to 2 chi in that model. The ground branch gives
the resonator frequency at photon number n, its shift from n = 0 is the pull, and K is the pull per photon at small n.
kerr_with_counter_rotating repeats K with the counter-rotating terms in a truncated product space.
"""
import numpy as np
from scipy.optimize import brentq, least_squares

N_CHARGE = 40          # charge states -N..N
N_LEVELS = 24          # levels kept in the sums


def spectrum(ej, ec, ng):
    n = np.arange(-N_CHARGE, N_CHARGE + 1)
    H = np.diag(4 * ec * (n - ng) ** 2) - 0.5 * ej * (np.eye(len(n), k=1) + np.eye(len(n), k=-1))
    E, V = np.linalg.eigh(H)
    top = ej - E[0]                                      # top of the cosine well (+E_J) above the ground state
    E, V = E[:N_LEVELS] - E[0], V[:, :N_LEVELS]
    nop = V.T @ np.diag(n - ng) @ V
    return E, nop, top


def fit_ej_ec(f_q, alpha):
    def res(p):
        E, _, _ = spectrum(p[0], p[1], 0.25)
        return [E[1] - f_q, (E[2] - E[1]) - (E[1] - E[0]) - alpha]
    ec0 = -alpha
    ej0 = (f_q + ec0) ** 2 / (8 * ec0)
    return least_squares(res, [ej0, ec0], x_scale=[1e3, 1e2]).x


def shifts(E, nop, g, w_r):
    """S_k for every level k, in MHz, for coupling g on the 0-1 matrix element."""
    G2 = (g * nop / abs(nop[0, 1])) ** 2
    D = E[:, None] - E[None, :]
    with np.errstate(divide="ignore"):
        T = 1 / (D + w_r) + 1 / (D - w_r)
    np.fill_diagonal(T, 0.0)
    np.fill_diagonal(G2, 0.0)
    return (G2 * T).sum(axis=1)


def solve(f_q, alpha, f_g, two_chi, n_ng=101, k_max=7):
    ej, ec = fit_ej_ec(f_q, alpha)
    ngs = np.linspace(0, 0.5, n_ng)
    specs = [spectrum(ej, ec, ng)[:2] for ng in ngs]
    w_r = f_g
    for _ in range(3):                                   # g from 2 chi (n_g average), bare w_r from S_0, iterate
        unit = np.array([shifts(E, nop, 1.0, w_r) for E, nop in specs])
        g = float(np.sqrt(two_chi / np.mean(unit[:, 1] - unit[:, 0])))
        w_r = f_g - g ** 2 * float(np.mean(unit[:, 0]))
    S = g ** 2 * unit
    pull = S[:, :k_max + 1] - S[:, [0]]                  # dip position of level k relative to f_g, per n_g
    E_mean = np.mean([E for E, _ in specs], axis=0)
    nop0 = specs[len(ngs) // 2][1]
    g12 = g * abs(nop0[1, 2] / nop0[0, 1])
    delta = f_q - w_r
    # closest approach of any dipole transition from level k to the resonator, over n_g
    near = []
    for k in range(k_max + 1):
        d = [np.min(np.abs(np.abs(E[k] - np.delete(E, k)) - w_r)[np.abs(np.delete(nop[k], k)) > 0.05 * abs(nop[0, 1])])
             for E, nop in specs]
        near.append(float(np.min(d)))
    well_top = spectrum(ej, ec, 0.25)[2]
    return dict(
        ej=float(ej), ec=float(ec), ej_over_ec=float(ej / ec), g=g, g12=float(g12), w_r_bare=float(w_r), delta=float(delta),
        n_crit=float((delta / (2 * g)) ** 2), n_crit_12=float(((E_mean[2] - E_mean[1] - w_r) / (2 * g12)) ** 2),
        matrix_ratio_12=float((nop0[1, 2] / nop0[0, 1]) ** 2), matrix_ratio_23=float((nop0[2, 3] / nop0[0, 1]) ** 2),
        levels_mhz=[float(x) for x in E_mean[:k_max + 2]], well_top_mhz=float(well_top),
        charge_dispersion_mhz=[float(np.ptp([E[k] for E, _ in specs])) for k in range(k_max + 1)],
        pull_min=[float(x) for x in pull.min(axis=0)], pull_max=[float(x) for x in pull.max(axis=0)],
        pull_median=[float(x) for x in np.median(pull, axis=0)],
        bare_min=float(np.min(-S[:, 0])), bare_max=float(np.max(-S[:, 0])),
        closest_to_resonator_mhz=near,
    )


def _branch(E, nn, g, w_r, N, k0):
    """Energy of the dressed state with N excitations that starts as |k0, N - k0> at g = 0 (RWA, neighbouring couplings).

    The block is tridiagonal, so its levels never cross as g grows and the state keeps its place in the order. Picking the state
    with the largest |k0> weight instead changes branch at about 1550 photons on Q6."""
    K = min(len(E), N + 1)
    start = np.array([E[k] + (N - k) * w_r for k in range(K)])
    H = np.diag(start)
    for k in range(K - 1):
        H[k, k + 1] = H[k + 1, k] = g * nn[k] * np.sqrt(N - k)
    return np.linalg.eigvalsh(H)[np.sum(start < start[k0])]


def _two_chi_rwa(E, nn, g, w_r):
    f_g = _branch(E, nn, g, w_r, 1, 0) - _branch(E, nn, g, w_r, 0, 0)
    f_e = _branch(E, nn, g, w_r, 2, 1) - _branch(E, nn, g, w_r, 1, 1)
    return f_e - f_g


def pull_curve(ej, ec, w_r, two_chi, n_list, ngs=(0.0, 0.25, 0.5), n_levels=12):
    """Ground-branch pull of the resonator (MHz) at each photon number in n_list, over n_g; K in MHz per photon."""
    out = []
    for ng in ngs:
        E, nop, _ = spectrum(ej, ec, ng)
        E = E[:n_levels]
        nn = np.array([abs(nop[k, k + 1] / nop[0, 1]) for k in range(n_levels - 1)])
        g = brentq(lambda g_: _two_chi_rwa(E, nn, g_, w_r) - two_chi, 5, 100)
        f = lambda n: _branch(E, nn, g, w_r, n + 1, 0) - _branch(E, nn, g, w_r, n, 0)
        f0 = f(0)
        out.append(dict(g=g, K=f(1) - f0, pulls=[f(int(n)) - f0 for n in n_list]))
    P = np.array([o["pulls"] for o in out])
    return dict(n=[float(n) for n in n_list], g_rwa=float(np.median([o["g"] for o in out])),
                K=float(np.median([o["K"] for o in out])), pull_median=[float(x) for x in np.median(P, axis=0)],
                pull_min=[float(x) for x in P.min(axis=0)], pull_max=[float(x) for x in P.max(axis=0)])


def kerr_with_counter_rotating(ej, ec, w_r, two_chi, n_levels=10, n_fock=14, ng=0.25):
    """K (MHz per photon) from the full product space with g n (a + a^dagger), g refitted to 2 chi."""
    E, nop, _ = spectrum(ej, ec, ng)
    E, nop = E[:n_levels], nop[:n_levels, :n_levels] / abs(nop[0, 1])
    a = np.diag(np.sqrt(np.arange(1, n_fock)), 1)
    H0 = np.kron(np.diag(E), np.eye(n_fock)) + w_r * np.kron(np.eye(n_levels), a.T @ a)
    X = np.kron(nop, a + a.T)

    def levels(g):
        w, v = np.linalg.eigh(H0 + g * X)
        return lambda k, m: w[np.argmax(np.abs(v[k * n_fock + m]))]

    def tc(g):
        L = levels(g)
        return (L(1, 1) - L(1, 0)) - (L(0, 1) - L(0, 0))
    g = brentq(lambda g_: tc(g_) - two_chi, 5, 100)
    L = levels(g)
    return float((L(0, 2) - L(0, 1)) - (L(0, 1) - L(0, 0))), float(g)


if __name__ == "__main__":
    import json
    r = solve(5095.8, -298.1, 6403.2, -0.489)
    print(json.dumps(r, indent=1))
