"""
================================================================================
SCIKIT-LEARN (sklearn) CHEAT SHEET: ALL SUB-MODULES (DRAWERS) & CORE TOOLS
================================================================================
Usage: Open this file in VS Code, press Ctrl+F to find any tool or sub-module,
       and copy-paste the exact import statement into your project.
================================================================================
"""

# ==============================================================================
# 1. DATASETS & SYNTHETIC DATA GENERATION (sklearn.datasets)
# Load built-in practice datasets or generate synthetic data for prototyping
# ==============================================================================
from sklearn.datasets import (
    load_iris,                  # Classic multi-class flower classification dataset
    load_diabetes,              # Classic regression dataset for disease progression
    fetch_california_housing,   # Real-world housing price regression dataset
    make_classification,        # Generate synthetic binary/multi-class datasets
    make_regression,            # Generate synthetic continuous regression datasets
)


# ==============================================================================
# 2. MISSING VALUE IMPUTATION (sklearn.impute)
# Fill missing values (NaN) before feeding data into ML algorithms
# ==============================================================================
from sklearn.impute import (
    SimpleImputer,              # Fill missing values using mean, median, mode, or constant
    KNNImputer,                 # Impute missing values using k-Nearest Neighbors
)


# ==============================================================================
# 3. DATA PREPROCESSING & FEATURE ENGINEERING (sklearn.preprocessing)
# Scale numerical features and encode categorical text variables
# ==============================================================================
from sklearn.preprocessing import (
    StandardScaler,             # Standardize features by removing mean and scaling to unit variance
    MinMaxScaler,               # Scale features to a fixed range, typically [0, 1]
    RobustScaler,               # Scale features using median and IQR (resistant to outliers)
    OneHotEncoder,              # Convert categorical text columns into binary (0/1) columns
    OrdinalEncoder,             # Encode ordered categories (e.g., Low, Medium, High) as integers
    LabelEncoder,               # Encode target labels (y) with values between 0 and n_classes-1
    PolynomialFeatures,         # Generate polynomial and interaction features
)


# ==============================================================================
# 4. MODEL SELECTION, SPLITTING & HYPERPARAMETER TUNING (sklearn.model_selection)
# Split datasets properly and tune hyperparameters without data leakage
# ==============================================================================
from sklearn.model_selection import (
    train_test_split,           # Split arrays or matrices into random train and test subsets
    cross_val_score,            # Evaluate a score by cross-validation
    KFold,                      # Standard K-Folds cross-validator
    StratifiedKFold,            # K-Folds cross-validator preserving class percentage ratios
    GridSearchCV,               # Exhaustive search over specified hyperparameter values
    RandomizedSearchCV,         # Randomized search over hyperparameters for faster tuning
)


# ==============================================================================
# 5. COLUMN-WISE TRANSFORMATIONS (sklearn.compose)
# Apply different preprocessing steps to numerical and categorical columns
# ==============================================================================
from sklearn.compose import (
    ColumnTransformer,          # Apply transformers to specific columns of an array or DataFrame
)


# ==============================================================================
# 6. WORKFLOW PIPELINES (sklearn.pipeline)
# Chain preprocessing steps and estimators together to prevent data leakage
# ==============================================================================
from sklearn.pipeline import (
    Pipeline,                   # Sequentially apply a list of transforms and a final estimator
    make_pipeline,              # Shorthand utility to construct a Pipeline without naming steps
)


# ==============================================================================
# 7. LINEAR MODELS (sklearn.linear_model)
# Fast, interpretable baseline models for regression and classification
# ==============================================================================
from sklearn.linear_model import (
    LinearRegression,           # Ordinary least squares linear regression
    LogisticRegression,         # Linear model for binary and multi-class classification
    Ridge,                      # Linear least squares with L2 regularization
    Lasso,                      # Linear model trained with L1 prior as regularizer
    SGDClassifier,              # Linear classifiers trained with Stochastic Gradient Descent
)


# ==============================================================================
# 8. DECISION TREES (sklearn.tree)
# Non-parametric rule-based models for classification and regression
# ==============================================================================
from sklearn.tree import (
    DecisionTreeClassifier,     # Decision tree classifier
    DecisionTreeRegressor,      # Decision tree regressor
    plot_tree,                  # Plot a decision tree diagram using matplotlib
)


# ==============================================================================
# 9. ENSEMBLE METHODS (sklearn.ensemble)
# Combine multiple base estimators to improve generalizability and robustness
# ==============================================================================
from sklearn.ensemble import (
    RandomForestClassifier,       # Ensemble of decision trees using bagging (classification)
    RandomForestRegressor,        # Ensemble of decision trees using bagging (regression)
    GradientBoostingClassifier,   # Sequential additive trees minimizing loss (classification)
    GradientBoostingRegressor,    # Sequential additive trees minimizing loss (regression)
    AdaBoostClassifier,           # Adaptive boosting classifier focusing on misclassified samples
    VotingClassifier,             # Soft/Hard voting ensemble combining different model types
)


# ==============================================================================
# 10. NEAREST NEIGHBORS (sklearn.neighbors)
# Instance-based learning using distance metrics
# ==============================================================================
from sklearn.neighbors import (
    KNeighborsClassifier,       # Classifier implementing the k-nearest neighbors vote
    KNeighborsRegressor,        # Regression based on k-nearest neighbors
)


# ==============================================================================
# 11. SUPPORT VECTOR MACHINES (sklearn.svm)
# Margin-maximizing models effective in high-dimensional spaces
# ==============================================================================
from sklearn.svm import (
    SVC,                        # C-Support Vector Classification
    SVR,                        # Epsilon-Support Vector Regression
)


# ==============================================================================
# 12. NAIVE BAYES (sklearn.naive_bayes)
# Fast probabilistic classifiers based on Bayes' theorem
# ==============================================================================
from sklearn.naive_bayes import (
    GaussianNB,                 # Gaussian Naive Bayes for continuous numerical features
    MultinomialNB,              # Multinomial Naive Bayes (widely used for text/NLP counts)
)


# ==============================================================================
# 13. CLUSTERING / UNSUPERVISED LEARNING (sklearn.cluster)
# Group unlabeled data into distinct clusters
# ==============================================================================
from sklearn.cluster import (
    KMeans,                     # K-Means clustering algorithm
    DBSCAN,                     # Density-Based Spatial Clustering of Applications with Noise
)


# ==============================================================================
# 14. DIMENSIONALITY REDUCTION (sklearn.decomposition)
# Compress high-dimensional datasets while retaining maximum variance
# ==============================================================================
from sklearn.decomposition import (
    PCA,                        # Principal Component Analysis
)


# ==============================================================================
# 15. EVALUATION METRICS (sklearn.metrics)
# Measure classification and regression model performance on test data
# ==============================================================================
from sklearn.metrics import (
    # --- Classification Metrics ---
    accuracy_score,             # Overall fraction of correct predictions
    precision_score,            # True Positives / (True Positives + False Positives)
    recall_score,               # True Positives / (True Positives + False Negatives)
    f1_score,                   # Harmonic mean of precision and recall
    confusion_matrix,           # Matrix evaluating classification accuracy per class
    classification_report,      # Text summary of precision, recall, F1, and support per class
    roc_auc_score,              # Area Under the Receiver Operating Characteristic Curve

    # --- Regression Metrics ---
    mean_absolute_error,        # Mean Absolute Error (MAE)
    mean_squared_error,         # Mean Squared Error (MSE)
    r2_score,                   # Coefficient of determination (R-squared)
)


# ==============================================================================
# VERIFICATION CHECK
# ==============================================================================
if __name__ == "__main__":
    print("Success! All 15 scikit-learn sub-modules and core tools imported cleanly.")
