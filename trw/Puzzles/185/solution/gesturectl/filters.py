"""Temporal filters: One-Euro smoothing and hysteresis latches."""
from __future__ import annotations

import math

import numpy as np


def _alpha(cutoff: float, dt: float) -> float:
    tau = 1.0 / (2 * math.pi * cutoff)
    return 1.0 / (1.0 + tau / dt)


class OneEuro:
    """One-Euro filter (Casiez et al. 2012) on a scalar or numpy array.

    Low speed -> low cutoff -> heavy smoothing (kills jitter while hovering).
    High speed -> cutoff rises with |velocity| * beta -> little lag on fast moves.
    """

    def __init__(self, min_cutoff: float = 1.0, beta: float = 0.0, d_cutoff: float = 1.0):
        self.min_cutoff = float(min_cutoff)
        self.beta = float(beta)
        self.d_cutoff = float(d_cutoff)
        self.x = None
        self.dx = None
        self.t = None

    def reset(self, value=None, t=None):
        self.x = None if value is None else np.asarray(value, dtype=np.float64).copy()
        self.dx = None if value is None else np.zeros_like(self.x)
        self.t = t

    def __call__(self, value, t: float):
        v = np.asarray(value, dtype=np.float64)
        if self.x is None or self.t is None:
            self.x, self.dx, self.t = v.copy(), np.zeros_like(v), t
            return self.x.copy()
        dt = t - self.t
        if dt <= 0:
            dt = 1e-3
        self.t = t
        dx = (v - self.x) / dt
        a_d = _alpha(self.d_cutoff, dt)
        self.dx = a_d * dx + (1 - a_d) * self.dx
        speed = float(np.linalg.norm(self.dx)) if self.dx.ndim else abs(float(self.dx))
        cutoff = self.min_cutoff + self.beta * speed
        a = _alpha(cutoff, dt)
        self.x = a * v + (1 - a) * self.x
        return self.x.copy()


class Latch:
    """Boolean with hysteresis: turns on above `on`, off below `off` (or the reverse if on < off)."""

    def __init__(self, on: float, off: float, state: bool = False):
        self.on, self.off, self.state = on, off, state

    def update(self, value: float) -> bool:
        if self.on >= self.off:  # high = active (e.g. finger extension)
            if not self.state and value >= self.on:
                self.state = True
            elif self.state and value <= self.off:
                self.state = False
        else:  # low = active (e.g. pinch distance)
            if not self.state and value <= self.on:
                self.state = True
            elif self.state and value >= self.off:
                self.state = False
        return self.state
