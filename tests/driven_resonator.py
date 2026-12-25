"""A driven resonator integrated step by step (Runge-Kutta), for the synthetic data of the tests.

It uses none of the closed forms in trace_common, so the tests also check those.
"""
import numpy as np


def field(detuning_mhz, kappa_mhz, pulse_us, dt=0.002):
    """Field per unit drive during a square pulse that starts with an empty resonator: array [time, detuning]."""
    rate = np.pi * kappa_mhz + 2j * np.pi * np.atleast_1d(np.asarray(detuning_mhz, float))
    slope = lambda a: 1 - rate * a
    a, out = np.zeros(len(rate), complex), []
    for _ in range(int(round(pulse_us / dt))):
        k1 = slope(a); k2 = slope(a + dt / 2 * k1); k3 = slope(a + dt / 2 * k2); k4 = slope(a + dt * k3)
        a = a + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(a)
    return np.array(out)


def probe_line(f, C, tau, d, phi, f0, kappa, pulse_us):
    """Mean signal of a probe pulse of length pulse_us at the frequencies f (notch resonator, cable delay tau)."""
    f = np.atleast_1d(np.asarray(f, float))
    response = np.pi * kappa * field(f - f0, kappa, pulse_us).mean(axis=0)
    return C * np.exp(-2j * np.pi * f * tau) * (1 - d * np.exp(1j * phi) * response)


def largest_photon_number(eps, detuning_mhz, kappa_mhz, pulse_us):
    return float(eps ** 2 * np.max(np.abs(field(detuning_mhz, kappa_mhz, pulse_us)) ** 2))
