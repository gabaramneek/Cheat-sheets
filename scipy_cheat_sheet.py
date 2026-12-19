"""
SciPy (Scientific Computing & Advanced Math) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, Linear Algebra (`scipy.linalg`),
Optimization & Root Finding (`scipy.optimize`), Integration & ODEs
(`scipy.integrate`), Interpolation (`scipy.interpolate`), Statistics & Hypothesis
Testing (`scipy.stats`), Signal Processing & FFT (`scipy.signal`, `scipy.fft`),
Spatial Distances & Trees (`scipy.spatial`), and Sparse Matrices (`scipy.sparse`).

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks are commented out so the file passes syntax checks cleanly and
stays safe to keep alongside your projects without running heavy computations.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U scipy numpy matplotlib
# import scipy
# print("SciPy version:", scipy.__version__)


# =============================================================================
# 2. LINEAR ALGEBRA (`scipy.linalg`)
# =============================================================================
# import numpy as np
# from scipy import linalg

# A = np.array([[4.0, 2.0], [1.0, 3.0]])
# b = np.array([1.0, 2.0])

# Solve linear system Ax = b (faster & more stable than inv(A) @ b)
# x = linalg.solve(A, b)

# Determinant, inverse, and matrix norm
# det_a = linalg.det(A)
# inv_a = linalg.inv(A)
# norm_a = linalg.norm(A, ord="fro")

# Decompositions (LU, QR, SVD, Cholesky, Eigenvalues)
# P, L, U = linalg.lu(A)
# Q, R = linalg.qr(A)
# U_s, s, Vh = linalg.svd(A)
# eigvals, eigvecs = linalg.eig(A)


# =============================================================================
# 3. OPTIMIZATION, CURVE FITTING & ROOT FINDING (`scipy.optimize`)
# =============================================================================
# import numpy as np
# from scipy.optimize import minimize, root_scalar, curve_fit, linprog

# A. Unconstrained / bounded minimization
# def rosenbrock(x):
#     return (1.0 - x[0]) ** 2 + 100.0 * (x[1] - x[0] ** 2) ** 2
# res = minimize(rosenbrock, x0=[0.0, 0.0], method="BFGS")  # Or "L-BFGS-B" with bounds=
# print("Minimum at:", res.x, "| Value:", res.fun)

# B. Root finding (solve f(x) = 0)
# sol = root_scalar(lambda x: x ** 3 - 2 * x - 5, bracket=[1.0, 3.0], method="brentq")
# print("Root:", sol.root)

# C. Nonlinear curve fitting (fit parameters to noisy sensor data)
# def exp_decay(t, a, k, c):
#     return a * np.exp(-k * t) + c
# t_data = np.linspace(0, 5, 50)
# y_data = exp_decay(t_data, 10.0, 0.8, 2.0) + np.random.default_rng(0).normal(0, 0.3, 50)
# params, cov = curve_fit(exp_decay, t_data, y_data, p0=[8.0, 0.5, 1.0])
# print("Fitted params (a, k, c):", params)

# D. Linear Programming (minimize c @ x subject to A_ub @ x <= b_ub)
# lp_res = linprog(c=[-1, -2], A_ub=[[1, 1], [2, 1]], b_ub=[4, 5], bounds=[(0, None), (0, None)])
# print("LP optimal x:", lp_res.x)


# =============================================================================
# 4. INTEGRATION & ODE SOLVERS (`scipy.integrate`)
# =============================================================================
# import numpy as np
# from scipy.integrate import quad, dblquad, solve_ivp

# Definite 1D integral
# val, err = quad(lambda x: np.sin(x) ** 2, 0.0, np.pi)
# print(f"Integral: {val:.6f} (est. error: {err:.2e})")

# Double integral
# val2d, err2d = dblquad(lambda y, x: x * y, 0, 1, lambda x: 0, lambda x: 2)

# Solving an ODE: dy/dt = -0.5 * y, y(0) = 10
# ode_sol = solve_ivp(
#     fun=lambda t, y: -0.5 * y,
#     t_span=(0.0, 10.0),
#     y0=[10.0],
#     t_eval=np.linspace(0, 10, 50),
#     method="RK45",
# )
# print("y(t) shape:", ode_sol.y.shape)


# =============================================================================
# 5. INTERPOLATION (`scipy.interpolate`)
# =============================================================================
# import numpy as np
# from scipy.interpolate import interp1d, CubicSpline

# x = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
# y = np.array([0.0, 0.8, 0.9, 0.1, -0.8])
# x_new = np.linspace(0.0, 4.0, 50)

# Linear / cubic interpolation
# f_lin = interp1d(x, y, kind="linear")
# y_lin = f_lin(x_new)

# Smooth cubic spline (supports derivatives via cs(x_new, nu=1))
# cs = CubicSpline(x, y)
# y_spline = cs(x_new)


# =============================================================================
# 6. STATISTICS, DISTRIBUTIONS & HYPOTHESIS TESTS (`scipy.stats`)
# =============================================================================
# import numpy as np
# from scipy import stats

# rng = np.random.default_rng(42)
# a = rng.normal(loc=70.0, scale=5.0, size=100)
# b = rng.normal(loc=72.5, scale=5.5, size=100)

# A. Distributions (PDF, CDF, PPF/quantiles, random sampling)
# norm_dist = stats.norm(loc=70, scale=5)
# pdf_at_75 = norm_dist.pdf(75)
# cdf_at_75 = norm_dist.cdf(75)
# p95 = norm_dist.ppf(0.95)                  # Inverse CDF (95th percentile)

# B. Hypothesis tests
# t_stat, p_val = stats.ttest_ind(a, b, equal_var=False)     # Welch's two-sample t-test
# u_stat, p_u = stats.mannwhitneyu(a, b)                     # Non-parametric alternative
# r_corr, p_r = stats.pearsonr(a, b)                         # Linear correlation
# rho, p_rho = stats.spearmanr(a, b)                         # Rank correlation
# ks_stat, p_ks = stats.kstest(a, "norm", args=(a.mean(), a.std()))
# chi2_stat, p_chi, dof, expected = stats.chi2_contingency([[20, 30], [15, 35]])

# C. Descriptive summary
# summary = stats.describe(a)
# print("Mean:", summary.mean, "| Skewness:", summary.skewness, "| Kurtosis:", summary.kurtosis)


# =============================================================================
# 7. SIGNAL PROCESSING & FFT (`scipy.signal`, `scipy.fft`)
# =============================================================================
# import numpy as np
# from scipy import signal, fft

# fs = 1000.0                                # Sampling rate (Hz)
# t = np.arange(0, 1.0, 1.0 / fs)
# sig = np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)

# A. Fast Fourier Transform (FFT) for vibration / frequency analysis
# freqs = fft.rfftfreq(len(t), d=1.0 / fs)
# spectrum = np.abs(fft.rfft(sig)) / len(t) * 2

# B. Digital Butterworth low-pass filter (zero-phase via filtfilt)
# sos = signal.butter(N=4, Wn=80.0, btype="low", fs=fs, output="sos")
# sig_filtered = signal.sosfiltfilt(sos, sig)

# C. Peak detection
# peaks, props = signal.find_peaks(sig[:100], height=0.8, distance=5)

# D. Welch Power Spectral Density (PSD)
# f_psd, psd = signal.welch(sig, fs=fs, nperseg=256)


# =============================================================================
# 8. SPATIAL DISTANCES & KD-TREES (`scipy.spatial`)
# =============================================================================
# import numpy as np
# from scipy.spatial import distance, KDTree

# pts = np.random.default_rng(0).random((100, 3))

# Pairwise distance matrix (condensed or squareform)
# d_mat = distance.cdist(pts[:5], pts[:5], metric="euclidean")
# cos_d = distance.cosine(pts[0], pts[1])    # 1 - cosine_similarity

# Fast nearest-neighbor lookup using KDTree
# tree = KDTree(pts)
# dists, idxs = tree.query([0.5, 0.5, 0.5], k=3)


# =============================================================================
# 9. SPARSE MATRICES (`scipy.sparse`)
# =============================================================================
# import numpy as np
# from scipy import sparse
# from scipy.sparse.linalg import spsolve

# Build CSR (Compressed Sparse Row) matrix — ideal for arithmetic & matrix-vector ops
# dense = np.array([[1, 0, 0], [0, 0, 2], [3, 0, 4]], dtype=float)
# csr = sparse.csr_matrix(dense)
# print("Non-zero elements:", csr.nnz)

# Convert back to dense or solve sparse linear system
# back_to_dense = csr.toarray()
# b = np.array([1.0, 2.0, 3.0])
# x_sparse = spsolve(csr, b)


if __name__ == "__main__":
    print("SciPy cheat sheet loaded cleanly (syntax OK)!")
