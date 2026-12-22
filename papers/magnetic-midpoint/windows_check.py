#!/usr/bin/env python3
"""Numerical check for windows.md (expanding magnetic midpoint windows).

One slice P, after scaling, has the kernel

    P(x,y) = (2 pi i tau)^(-1/2) exp(i r^2/(2 tau)) exp(i r B(w)) v(r/R),
    r = x - y,  w = (x + y)/2,  R = c/tau.

In the code the slice is Slice.T and the weight operator Omega of
windows.md, Eq. (5), is Weight.A; the printed tables call them P and W.

The script discretises K on a periodic grid.  The free part is a Fourier
multiplier.  The magnetic part is supported on midpoints inside supp B and is
stored as a band around the antidiagonal.

Checks, for the potential with B'' = beta on a central patch and
|B''| <= beta everywhere:

 1. one-step L^2 norm against the symbol prediction sup v^2/D;
 2. the weighted one-step inequality P* W P <= (1 + C tau) W of Theorem A,
    as a generalised eigenvalue on states supported in |x| <= R/2 + rho + 1,
    which contains every input that a chord meeting supp B can reach;
 3. the L^2 norm of the n-slice product at fixed n*tau;
 4. one-step norms above the threshold, where they grow as tau decreases.

Run:  OPENBLAS_NUM_THREADS=1 python3 windows_check.py          (under a minute)
      OPENBLAS_NUM_THREADS=1 python3 windows_check.py --long   (several minutes)
"""
import sys
import time
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.sparse.linalg import LinearOperator, eigsh, cg

# ---------------------------------------------------------------- profiles


def step(t):
    """Smooth step: 0 for t <= 0, 1 for t >= 1."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    f = np.where(t > 0, np.exp(-1.0 / np.maximum(t, 1e-300)), 0.0)
    g = np.where(t < 1, np.exp(-1.0 / np.maximum(1.0 - t, 1e-300)), 0.0)
    return f / (f + g)


def flat_top(s, plateau, edge):
    """Even, 1 on |s| <= plateau, 0 on |s| >= edge."""
    return step((edge - np.abs(s)) / (edge - plateau))


class Potential:
    """B in C_c^infty with B'' = beta*[theta(w) - (theta(w+a)+theta(w-a))/2]."""

    def __init__(self, beta=4.0, b=0.4, t=0.4):
        self.beta, self.b = beta, b
        a = 2.0 * (b + t)
        self.rho = a + b + t
        m = 240001
        self.grid = np.linspace(-self.rho, self.rho, m)
        hw = self.grid[1] - self.grid[0]
        th = lambda w: flat_top(w, b, b + t)
        b2 = beta * (th(self.grid) - 0.5 * th(self.grid + a) - 0.5 * th(self.grid - a))
        b1 = np.cumsum(b2) * hw
        b1 -= 0.5 * (b1 + b1[::-1])[0]          # odd part only
        b0 = np.cumsum(b1) * hw
        b0 -= np.linspace(b0[0], b0[-1], m)     # remove rounding drift
        self.table = b0
        self.maxB = np.abs(b0).max()
        self.maxB1 = np.abs(b1).max()

    def __call__(self, w):
        return np.interp(w, self.grid, self.table, left=0.0, right=0.0)


# ---------------------------------------------------------------- one slice


class Slice:
    def __init__(self, pot, tau, c, plateau, half_box, over=1.6):
        self.pot, self.tau, self.c = pot, tau, c
        R = self.R = c / tau
        kmax = R / tau + 0.5 * R * pot.maxB1 + pot.maxB
        dx0 = np.pi / (over * kmax)
        N = int(2 ** np.ceil(np.log2(2.0 * half_box / dx0)))
        self.N = N
        self.dx = dx = 2.0 * half_box / N
        self.x = (np.arange(N) - N // 2) * dx
        self.k = 2.0 * np.pi * np.fft.fftfreq(N, d=dx)
        pref = dx / np.sqrt(2j * np.pi * tau)
        v = lambda r: flat_top(r / R, plateau, 1.0)
        self.v = v
        # free part: periodic convolution
        m0 = int(np.floor(R / dx))
        rr = np.arange(-m0, m0 + 1) * dx
        ker = np.zeros(N, dtype=complex)
        ker[np.arange(-m0, m0 + 1) % N] = pref * np.exp(0.5j * rr ** 2 / tau) * v(rr)
        self.mult = np.fft.fft(ker)
        # magnetic part: rows i (centred), columns j = -i + q, |q| <= m
        m = self.m = int(np.floor(2.0 * pot.rho / dx))
        I = self.I = int(np.ceil((R / dx + m) / 2.0)) + 1
        q = np.arange(-m, m + 1)
        Bq = pot(0.5 * q * dx)[None, :]
        r = (2.0 * np.arange(-I, I + 1)[:, None] - q[None, :]) * dx
        base = pref * np.exp(0.5j * r ** 2 / tau) * v(r)
        phase = np.exp(1j * r * Bq)
        # window element t corresponds to q = m - t
        self.K1 = np.ascontiguousarray((base * (phase - 1.0))[:, ::-1])
        self.K1a = np.ascontiguousarray(np.conj(base * (np.conj(phase) - 1.0))[:, ::-1])
        self.c0 = N // 2

    def _band(self, K, u):
        I, m, c0 = self.I, self.m, self.c0
        # centred index p = idx - c0.  seg[s] = u_c[I + m - s], so that
        # win[i' + I, t] = u_c[-i' + q] with q = m - t.
        lo = c0 - I - m
        seg = u[lo: lo + 2 * (I + m) + 1][::-1]
        win = sliding_window_view(seg, 2 * m + 1)
        out = np.zeros_like(u)
        out[c0 - I: c0 + I + 1] = np.einsum('it,it->i', K, win)
        return out

    def T(self, u):
        return np.fft.ifft(self.mult * np.fft.fft(u)) + self._band(self.K1, u)

    def Tadj(self, g):
        return np.fft.ifft(np.conj(self.mult) * np.fft.fft(g)) + self._band(self.K1a, g)


# ---------------------------------------------------------------- weight A


class Weight:
    """A = pi_+ alpha(tau x) pi_+ + pi_- alpha(-tau x) pi_-  (Theorem A)."""

    def __init__(self, sl, beta, c_psi=1.0):
        tau, c = sl.tau, sl.c
        dmin = 1.0 - 0.25 * c * beta
        self.kappa = -np.log(dmin) / c
        t0 = 0.5 * c + 1.0
        tt = np.linspace(0.0, t0 + 1.0, 40001)
        chi = flat_top(tt, t0, t0 + 1.0)
        ell_tab = np.concatenate(([0.0], np.cumsum(0.5 * (chi[1:] + chi[:-1])) * (tt[1] - tt[0])))
        t = tau * sl.x
        ell = np.sign(t) * np.interp(np.abs(t), tt, ell_tab, right=ell_tab[-1])
        self.ap = np.exp(-self.kappa * ell)
        self.am = np.exp(self.kappa * ell)
        theta = 0.5 * np.pi * step((tau * sl.k + c_psi) / (2.0 * c_psi))
        self.pp, self.pm = np.sin(theta), np.cos(theta)

    def A(self, u):
        uh = np.fft.fft(u)
        up = np.fft.ifft(self.pp * uh)
        um = np.fft.ifft(self.pm * uh)
        return np.fft.ifft(self.pp * np.fft.fft(self.ap * up) + self.pm * np.fft.fft(self.am * um))


# ---------------------------------------------------------------- checks


def product_norm(sl, n, tol=1e-4):
    """L^2 norm of the n-slice product (Lanczos on its Gram operator)."""
    def gram(u):
        for _ in range(n):
            u = sl.T(u)
        for _ in range(n):
            u = sl.Tadj(u)
        return u

    op = LinearOperator((sl.N, sl.N), matvec=gram, dtype=complex)
    lam = eigsh(op, k=1, which='LA', tol=tol, return_eigenvectors=False)
    return np.sqrt(lam.max())


def one_step_norm(sl, k=1, tol=1e-6):
    op = LinearOperator((sl.N, sl.N), matvec=lambda u: sl.Tadj(sl.T(u)), dtype=complex)
    lam = eigsh(op, k=k, which='LA', tol=tol, return_eigenvectors=False)
    return np.sqrt(lam.max())


def symbol_prediction(c, beta, plateau):
    s = np.linspace(0.0, 1.0, 200001)[:-1]
    return np.sqrt((flat_top(s, plateau, 1.0) ** 2 / (1.0 - 0.25 * s * c * beta)).max())


def lyapunov_rate(sl, wt, x0, tol=1e-5):
    """max over u supported in |x| <= x0 of <Tu,ATu>/<u,Au> - 1."""
    idx = np.where(np.abs(sl.x) <= x0)[0]
    n = idx.size

    def emb(z):
        u = np.zeros(sl.N, dtype=complex)
        u[idx] = z
        return u

    H = LinearOperator((n, n), matvec=lambda z: sl.Tadj(wt.A(sl.T(emb(z))))[idx], dtype=complex)
    M = LinearOperator((n, n), matvec=lambda z: wt.A(emb(z))[idx], dtype=complex)

    def minv(z):
        sol, _ = cg(M, z, rtol=1e-10, maxiter=400)
        return sol

    Minv = LinearOperator((n, n), matvec=minv, dtype=complex)
    lam = eigsh(H, k=1, M=M, Minv=Minv, which='LA', tol=tol, return_eigenvectors=False)
    lam0 = eigsh(LinearOperator((n, n), matvec=lambda z: sl.Tadj(sl.T(emb(z)))[idx], dtype=complex),
                 k=1, which='LA', tol=tol, return_eigenvectors=False)
    return lam.max() - 1.0, lam0.max() - 1.0


def self_test(pot):
    """Compare the fast slice with a direct evaluation of the kernel."""
    tau, c = 0.2, 0.75
    sl = Slice(pot, tau, c, 0.8, half_box=20.0)
    rng = np.random.default_rng(1)
    u = rng.standard_normal(sl.N) + 1j * rng.standard_normal(sl.N)
    g = rng.standard_normal(sl.N) + 1j * rng.standard_normal(sl.N)
    adj = abs(np.vdot(g, sl.T(u)) - np.vdot(sl.Tadj(g), u))
    box = sl.N * sl.dx
    e = np.zeros(sl.N, dtype=complex)
    ref = np.zeros(sl.N, dtype=complex)
    for j in (sl.N // 2 - 300, sl.N // 2 + 17, sl.N // 2 + 401):
        e[j] = rng.standard_normal() + 1j
        r = (sl.x - sl.x[j] + 0.5 * box) % box - 0.5 * box
        w = sl.x[j] + 0.5 * r
        ref += (sl.dx / np.sqrt(2j * np.pi * tau) * np.exp(0.5j * r ** 2 / tau)
                * np.exp(1j * r * pot(w)) * sl.v(r) * e[j])
    err = np.abs(ref - sl.T(e)).max()
    print(f"self-test: |<g,Pu> - <P*g,u>| = {adj:.1e}, fast slice vs direct kernel = {err:.1e}")
    assert adj < 1e-10 and err < 1e-12


def main():
    long_run = "--long" in sys.argv
    t_start = time.time()
    beta, plateau = 4.0, 0.8
    pot = Potential(beta=beta)
    self_test(pot)
    print(f"potential: beta = sup|B''| = {beta}, supp B = [-{pot.rho:.1f},{pot.rho:.1f}], "
          f"max|B| = {pot.maxB:.3f}, max|B'| = {pot.maxB1:.3f}")
    print(f"window: flat on |s| <= {plateau}, zero on |s| >= 1;  R = c/tau")
    cases = [(0.9, (0.1, 0.07, 0.05))]
    if long_run:
        cases = [(0.75, (0.1, 0.07, 0.05, 0.035)), (0.9, (0.1, 0.07, 0.05, 0.035))]
    for c_sub, taus in cases:
        print()
        print(f"1-2. subcritical c = {c_sub} (c*beta = {c_sub*beta:g});"
              f" symbol prediction for ||P||: {symbol_prediction(c_sub, beta, plateau):.4f}")
        print("   tau      R      N    ||P||   max |Pu|^2/|u|^2 - 1   max <Pu,WPu>/<u,Wu> - 1   (..)/tau")
        for tau in taus:
            R = c_sub / tau
            x0 = 0.5 * R + pot.rho + 1.0
            sl = Slice(pot, tau, c_sub, plateau, half_box=x0 + R + 4.0)
            wt = Weight(sl, beta)
            nrm = one_step_norm(sl)
            lyap, plain = lyapunov_rate(sl, wt, x0)
            print(f"  {tau:5.3f} {R:6.2f} {sl.N:6d}  {nrm:6.4f}         {plain:8.4f}"
                  f"                {lyap:8.4f}           {lyap/tau:6.3f}", flush=True)
        print(f"   [{time.time()-t_start:.1f} s]")
    c_sub, c_sup = 0.9, 1.4            # plateau*c_sup*beta = 4.48 > 4
    print()
    print("3. n-slice products at n*tau = 1: L^2 norm ||P^n||")
    print(f"   tau    n    c = {c_sub}    c = {c_sup}")
    for tau in (0.2, 0.14, 0.1) + ((0.07,) if long_run else ()):
        n = int(round(1.0 / tau))
        row = []
        for c in (c_sub, c_sup):
            R = c / tau
            sl = Slice(pot, tau, c, plateau, half_box=n * R + 0.5 * R + pot.rho + 4.0)

            row.append(product_norm(sl, n))
        print(f"  {tau:5.3f} {n:4d}   {row[0]:7.4f}     {row[1]:7.4f}", flush=True)
    print(f"   [{time.time()-t_start:.1f} s]")
    print()
    print(f"4. supercritical c = {c_sup} (plateau*c*beta = {plateau*c_sup*beta:g}): one-step norm")
    print("   tau      R    ||P||    ||P||*sqrt(tau)")
    for tau in (0.2, 0.14, 0.1, 0.07):
        R = c_sup / tau
        sl = Slice(pot, tau, c_sup, plateau, half_box=1.5 * R + pot.rho + 4.0)
        nrm = one_step_norm(sl, tol=1e-5)
        print(f"  {tau:5.3f} {R:6.2f}  {nrm:6.4f}     {nrm*np.sqrt(tau):6.4f}", flush=True)
    print(f"   [{time.time()-t_start:.1f} s]")


if __name__ == "__main__":
    main()
