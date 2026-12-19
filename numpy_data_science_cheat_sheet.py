"""
NumPy for Data Science - Comprehensive Cheat Sheet
Levels: Beginner | Intermediate | Advanced

Note: This file is written as a runnable reference script. Each section uses
clean variable names and inline # comments explaining usage.
"""

import numpy as np


# =============================================================================
# LEVEL 1: BEGINNER
# =============================================================================

# --- 1. Creating Arrays ---
a1 = np.array([1, 2, 3, 4])                      # 1D array from a Python list
a2 = np.array([[1, 2, 3], [4, 5, 6]])            # 2D array (matrix) from nested lists
zeros = np.zeros((3, 4))                         # 3x4 array filled with 0.0
ones = np.ones((2, 3), dtype=int)                # 2x3 integer array filled with 1
full_arr = np.full((2, 2), 7)                    # 2x2 array filled with constant value 7
eye = np.eye(3)                                  # 3x3 identity matrix (1s on diagonal)
seq = np.arange(0, 10, 2)                        # [0, 2, 4, 6, 8]: start, stop (excl.), step
lin = np.linspace(0, 1, 5)                       # 5 evenly spaced values from 0 to 1 (incl.)

# --- 2. Inspecting Array Properties ---
_ = a2.shape                                     # Tuple of dimensions: (2, 3)
_ = a2.ndim                                      # Number of dimensions (axes): 2
_ = a2.size                                      # Total number of elements: 6
_ = a2.dtype                                     # Data type of elements (e.g., int64, float64)
a2_float = a2.astype(np.float32)                 # Cast array to a different data type

# --- 3. Basic Indexing & Slicing ---
val = a1[0]                                      # First element of 1D array
last = a1[-1]                                    # Last element of 1D array
sub1 = a1[1:3]                                   # Slice elements at index 1 and 2
elem = a2[1, 2]                                  # Row 1, Column 2 element (0-indexed)
row0 = a2[0, :]                                  # Entire first row
col1 = a2[:, 1]                                  # Entire second column
sub2 = a2[:, 0:2]                                # All rows, columns 0 and 1
# Note: Slices return VIEWS (modifying a slice modifies the original array)
view_copy = a1[1:3].copy()                       # Use .copy() to create an independent copy

# --- 4. Element-wise Math & Comparisons ---
x = np.array([1, 2, 3])
y = np.array([10, 20, 30])
_ = x + y                                        # Element-wise addition: [11, 22, 33]
_ = x * y                                        # Element-wise multiplication: [10, 40, 90]
_ = x ** 2                                       # Element-wise power: [1, 4, 9]
_ = x + 5                                        # Add scalar to every element
_ = np.sqrt(y)                                   # Square root of each element
_ = np.exp(x)                                    # Exponential (e^x) of each element
_ = np.log(y)                                    # Natural logarithm of each element
_ = x > 1                                        # Boolean array: [False, True, True]

# --- 5. Basic Aggregations ---
_ = np.sum(a2)                                   # Sum of all elements
_ = np.mean(a2)                                  # Arithmetic mean of all elements
_ = np.median(a2)                                # Median of all elements
_ = np.std(a2)                                   # Standard deviation (ddof=0 by default)
_ = np.var(a2)                                   # Variance
_ = np.min(a2), np.max(a2)                       # Minimum and maximum values
_ = np.sum(a2, axis=0)                           # Sum down columns (collapse rows)
_ = np.sum(a2, axis=1)                           # Sum across rows (collapse columns)
_ = np.argmin(a1), np.argmax(a1)                 # Index of minimum / maximum element


# =============================================================================
# LEVEL 2: INTERMEDIATE
# =============================================================================

# --- 6. Reshaping & Combining Arrays ---
r = np.arange(12)
mat = r.reshape(3, 4)                            # Reshape 1D array into 3x4 matrix
auto_r = r.reshape(2, -1)                        # -1 lets NumPy infer the column count (6)
flat_view = mat.ravel()                          # Flatten to 1D (returns a view if possible)
flat_copy = mat.flatten()                        # Flatten to 1D (always returns a copy)
transposed = mat.T                               # Transpose rows and columns (shape 4x3)
expanded = a1[np.newaxis, :]                     # Add a new axis -> shape (1, 4)
squeezed = np.squeeze(expanded)                  # Remove axes of length 1 -> shape (4,)

m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
_ = np.concatenate([m1, m2], axis=0)             # Stack vertically (along rows)
_ = np.concatenate([m1, m2], axis=1)             # Stack horizontally (along columns)
_ = np.vstack([m1, m2])                          # Convenience vertical stack
_ = np.hstack([m1, m2])                          # Convenience horizontal stack
_ = np.stack([m1, m2], axis=0)                   # Join along a brand-new axis -> (2, 2, 2)
parts = np.split(r, 3)                           # Split into 3 equal sub-arrays

# --- 7. Boolean Masking & Fancy Indexing ---
data = np.array([10, 25, 3, 42, 7, 18])
mask = (data > 10) & (data < 40)                 # Combine conditions with & (and), | (or), ~ (not)
filtered = data[mask]                            # Select elements matching condition: [25, 18]
replaced = np.where(data > 15, data, 0)          # If True keep data, else 0 (vectorized ternary)
indices = np.where(data > 15)[0]                 # Indices where condition is True
fancy = data[[0, 2, 5]]                          # Select specific elements by index list

# --- 8. Broadcasting Rules ---
# Two dimensions are compatible when they are equal or one of them is 1.
col_vec = np.array([[1], [2], [3]])              # Shape (3, 1)
row_vec = np.array([10, 20, 30, 40])             # Shape (4,) -> treated as (1, 4)
grid = col_vec + row_vec                         # Result shape (3, 4) via broadcasting

# --- 9. Random Number Generation (Modern Generator API) ---
rng = np.random.default_rng(seed=42)             # Reproducible random number generator
_ = rng.random((2, 3))                           # Uniform floats in [0.0, 1.0)
_ = rng.integers(0, 100, size=5)                 # Random integers in [0, 100)
_ = rng.normal(loc=0.0, scale=1.0, size=100)     # Normal (Gaussian) distribution
_ = rng.choice([10, 20, 30], size=5, replace=True) # Random sampling with replacement
sample_arr = np.arange(10)
rng.shuffle(sample_arr)                          # Shuffle array in-place

# --- 10. Handling Missing Data (NaN) ---
nan_arr = np.array([1.0, np.nan, 3.0, np.nan, 5.0])
_ = np.isnan(nan_arr)                            # Boolean mask locating NaN values
_ = np.nanmean(nan_arr)                          # Mean ignoring NaN values: 3.0
_ = np.nansum(nan_arr)                           # Sum ignoring NaN values: 9.0
_ = np.nanstd(nan_arr)                           # Std dev ignoring NaN values
cleaned = nan_arr[~np.isnan(nan_arr)]            # Drop NaN values
filled = np.nan_to_num(nan_arr, nan=0.0)         # Replace NaNs with 0.0

# --- 11. Sorting, Unique Values & Set Operations ---
unsorted = np.array([30, 10, 50, 20, 10])
_ = np.sort(unsorted)                            # Returns sorted copy: [10, 10, 20, 30, 50]
_ = np.argsort(unsorted)                         # Indices that would sort the array
vals, counts = np.unique(unsorted, return_counts=True) # Unique values and their frequencies
_ = np.intersect1d([1, 2, 3], [2, 3, 4])         # Common elements: [2, 3]
_ = np.setdiff1d([1, 2, 3], [2, 3, 4])           # Elements in first but not second: [1]

# --- 12. Common Data Science Statistics ---
s1 = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
s2 = np.array([2.1, 3.9, 6.2, 8.0, 9.8])
_ = np.percentile(s1, [25, 50, 75])              # Quartiles (Q1, median, Q3)
_ = np.corrcoef(s1, s2)                          # Pearson correlation coefficient matrix
_ = np.cov(s1, s2)                               # Covariance matrix
counts_h, bin_edges = np.histogram(s1, bins=3)   # Histogram counts and bin boundaries
_ = np.clip(s1, 2.0, 4.0)                        # Limit values to [2.0, 4.0] (outlier capping)


# =============================================================================
# LEVEL 3: ADVANCED
# =============================================================================

# --- 13. Linear Algebra (np.linalg) ---
A = np.array([[4.0, 2.0], [1.0, 3.0]])
b = np.array([1.0, 2.0])
_ = A @ A                                        # Matrix multiplication (same as np.matmul)
_ = np.dot(A, b)                                 # Dot product / matrix-vector multiplication
_ = np.linalg.det(A)                             # Determinant of matrix A
_ = np.linalg.inv(A)                             # Matrix inverse (for invertible square matrices)
_ = np.linalg.pinv(A)                            # Moore-Penrose pseudoinverse (safe for singular)
_ = np.linalg.solve(A, b)                        # Solve linear system Ax = b accurately
eigvals, eigvecs = np.linalg.eig(A)              # Eigenvalues and right eigenvectors
U, S, Vt = np.linalg.svd(A)                      # Singular Value Decomposition (PCA foundation)
_ = np.linalg.norm(b, ord=2)                     # L2 (Euclidean) vector norm

# --- 14. Einstein Summation (np.einsum) ---
# Express complex tensor operations cleanly and often faster than nested calls.
u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
_ = np.einsum('i,i->', u, v)                     # Dot product: 32
_ = np.einsum('i,j->ij', u, v)                   # Outer product -> (3, 3)
_ = np.einsum('ij->ji', A)                       # Matrix transpose
_ = np.einsum('ii->', A)                         # Matrix trace (sum of diagonal)
_ = np.einsum('ij,jk->ik', A, A)                 # Matrix multiplication

# --- 15. Vectorization & Avoiding Python Loops ---
# Pairwise Euclidean distance matrix without loops using broadcasting
pts = rng.normal(size=(5, 2))                    # 5 points in 2D space
diff = pts[:, np.newaxis, :] - pts[np.newaxis, :, :]  # Shape (5, 5, 2)
dist_matrix = np.sqrt(np.sum(diff ** 2, axis=-1))# Shape (5, 5) pairwise distances

# np.vectorize is syntactic sugar (still runs a Python loop; prefer native ufuncs)
def custom_fn(val):
    return val ** 2 if val > 0 else 0
vfunc = np.vectorize(custom_fn)
_ = vfunc(np.array([-2, -1, 0, 3, 4]))

# --- 16. Structured Arrays (Heterogeneous Tabular Data) ---
dt = np.dtype([('name', 'U10'), ('age', 'i4'), ('score', 'f4')])
people = np.array([('Alice', 28, 91.5), ('Bob', 35, 84.0)], dtype=dt)
_ = people['name']                               # Access column by field name
_ = people[people['age'] > 30]['score']          # Filter structured array like a mini DataFrame

# --- 17. Memory Layout, Strides & Sliding Windows ---
c_arr = np.ascontiguousarray(mat)                # Row-major (C-order) memory layout
f_arr = np.asfortranarray(mat)                   # Column-major (Fortran-order) memory layout
_ = c_arr.flags['C_CONTIGUOUS']                  # Check memory contiguity (key for speed)
_ = c_arr.strides                                # Bytes to step in each dimension
_ = np.shares_memory(mat, mat.T)                 # True if two arrays share underlying buffer

# Zero-copy rolling/sliding windows for time-series features
ts = np.arange(1, 8)                             # [1, 2, 3, 4, 5, 6, 7]
windows = np.lib.stride_tricks.sliding_window_view(ts, window_shape=3)
rolling_mean = windows.mean(axis=1)              # 3-step moving average: [2, 3, 4, 5, 6]

# --- 18. Efficient File I/O & Memory Mapping ---
# Uncomment to save/load on disk:
# np.save('array.npy', a2)                       # Save single binary .npy file
# loaded = np.load('array.npy')                  # Fast binary reload
# np.savez_compressed('bundle.npz', x=a1, y=a2)  # Save multiple arrays compressed
# mmap = np.memmap('huge.dat', dtype='float32', mode='r', shape=(10000, 10000)) # Read huge files lazily

# --- 19. Practical Data Science Mini-Patterns ---
# Z-score standardization (zero mean, unit variance per feature/column)
X = rng.normal(loc=50, scale=15, size=(100, 4))
X_std = (X - X.mean(axis=0)) / X.std(axis=0)

# Min-Max normalization to [0, 1] per feature/column
X_mm = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))

# Numerically stable Softmax (subtract max to prevent overflow in np.exp)
logits = np.array([2.0, 1.0, 0.1])
exp_shifted = np.exp(logits - np.max(logits))
probs = exp_shifted / np.sum(exp_shifted)

if __name__ == '__main__':
    print("NumPy cheat sheet executed successfully!")
    print(f"NumPy version: {np.__version__}")
    print(f"Sample rolling mean: {rolling_mean}")
    print(f"Sample softmax probs: {np.round(probs, 4)}")
