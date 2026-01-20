#!/usr/bin/env python3
"""
=============================================================================
ML BASICS - LESSON 1: Machine Learning Overview
=============================================================================
Interactive lesson covering ML fundamentals, types, pipeline, and key concepts.

Run this file: python 01_ml_overview.py

Note: This lesson uses NumPy for demonstrations.
Install if needed: pip install numpy
=============================================================================
"""

import numpy as np

def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def interactive_check(question, correct_answer, hint=""):
    """Interactive quiz function"""
    print(f"\n>>> QUICK CHECK: {question}")
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == str(correct_answer).lower():
        print("[CORRECT] Great job!")
        return True
    else:
        print(f"[X] Not quite. The answer is: {correct_answer}")
        if hint:
            print(f"   Hint: {hint}")
        return False

def main():
    print_section("ML BASICS LESSON 1: Machine Learning Overview")

    print("""
    Welcome to Machine Learning!

    This lesson covers the fundamental concepts you need to understand
    before diving into specific algorithms.

    In this lesson, you'll learn:
    * What is machine learning (supervised, unsupervised, reinforcement)
    * Types of problems (classification, regression, clustering)
    * The ML pipeline (data collection to deployment)
    * Overfitting vs underfitting
    * Train/test/validation splits
    * Cross-validation
    * Bias-variance tradeoff

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: What is Machine Learning?
    # =========================================================================
    print_section("1. What is Machine Learning?")

    print("""
    Machine Learning is a field of artificial intelligence where computers
    learn patterns from data instead of being explicitly programmed.

    Traditional Programming:
    +-----------------+
    |  Rules + Data   |  -->  Program  -->  Output
    +-----------------+

    Machine Learning:
    +-----------------+
    |  Data + Output  |  -->  ML Algorithm  -->  Model (Rules)
    +-----------------+

    Key Idea: Instead of writing rules, we let the algorithm discover them!

    Example:
    - Traditional: Write rules to detect spam emails (contains "FREE", etc.)
    - ML: Show thousands of spam/not-spam emails, let algorithm learn patterns
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Types of Machine Learning
    # =========================================================================
    print_section("2. Types of Machine Learning")

    print("""
    +=====================================================================+
    |                    THREE MAIN TYPES OF ML                           |
    +=====================================================================+
    |                                                                     |
    |  1. SUPERVISED LEARNING                                             |
    |     - Data has labeled outputs (answers)                            |
    |     - Goal: Learn mapping from inputs to outputs                    |
    |     - Examples: Spam detection, price prediction                    |
    |                                                                     |
    |     Input Data:                                                     |
    |     +------------+---------+                                        |
    |     | Features   | Label   |   <-- We know the correct answer       |
    |     +------------+---------+                                        |
    |     | [email 1]  | spam    |                                        |
    |     | [email 2]  | not spam|                                        |
    |     | [email 3]  | spam    |                                        |
    |     +------------+---------+                                        |
    |                                                                     |
    +---------------------------------------------------------------------+
    |                                                                     |
    |  2. UNSUPERVISED LEARNING                                           |
    |     - Data has NO labels                                            |
    |     - Goal: Find patterns, structure, or groups in data             |
    |     - Examples: Customer segmentation, anomaly detection            |
    |                                                                     |
    |     Input Data:                                                     |
    |     +------------+                                                  |
    |     | Features   |   <-- No labels, just data                       |
    |     +------------+                                                  |
    |     | [user 1]   |       Find hidden patterns!                      |
    |     | [user 2]   |                                                  |
    |     | [user 3]   |                                                  |
    |     +------------+                                                  |
    |                                                                     |
    +---------------------------------------------------------------------+
    |                                                                     |
    |  3. REINFORCEMENT LEARNING                                          |
    |     - Agent learns by interacting with environment                  |
    |     - Gets rewards/penalties for actions                            |
    |     - Goal: Maximize cumulative reward                              |
    |     - Examples: Game playing, robotics, self-driving cars           |
    |                                                                     |
    |         +-------+    action     +-----------+                       |
    |         | Agent | ------------> | Environment|                      |
    |         +-------+ <------------ +-----------+                       |
    |                   reward + state                                    |
    |                                                                     |
    +=====================================================================+
    """)

    interactive_check(
        "What type of ML would you use to group customers by behavior (no labels)?",
        "unsupervised",
        "Unsupervised learning finds patterns without labeled data"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Supervised Learning - Classification vs Regression
    # =========================================================================
    print_section("3. Supervised Learning: Classification vs Regression")

    print("""
    Supervised learning has two main problem types:

    +-----------------------------------------------------------------------+
    |                        CLASSIFICATION                                  |
    +-----------------------------------------------------------------------+
    |  Output: DISCRETE categories/classes                                   |
    |                                                                        |
    |  Examples:                                                             |
    |  - Email: spam or not spam (binary)                                    |
    |  - Image: cat, dog, bird (multi-class)                                 |
    |  - Medical: disease type A, B, C, or none                              |
    |                                                                        |
    |  Visualization:                                                        |
    |       ^                                                                |
    |       |   x x x      Decision                                          |
    |   F2  |        x    Boundary                                           |
    |       |   x x  |  o o                                                  |
    |       |        | o  o o                                                |
    |       |        |   o                                                   |
    |       +--------+----------->                                           |
    |                     F1                                                 |
    |       x = Class 0,  o = Class 1                                        |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    |                          REGRESSION                                    |
    +-----------------------------------------------------------------------+
    |  Output: CONTINUOUS numerical value                                    |
    |                                                                        |
    |  Examples:                                                             |
    |  - House price prediction ($250,000, $375,500, ...)                    |
    |  - Temperature forecasting (72.5F, 68.2F, ...)                         |
    |  - Stock price prediction ($152.37, $148.92, ...)                      |
    |                                                                        |
    |  Visualization:                                                        |
    |       ^                                                                |
    |       |              . .                                               |
    |   y   |          . .                                                   |
    |       |      . .     <-- Best fit line                                 |
    |       |  . .                                                           |
    |       | .                                                              |
    |       +----------------------->                                        |
    |                x                                                       |
    +-----------------------------------------------------------------------+
    """)

    print("""
    Quick comparison:

    +------------------+------------------------+-------------------------+
    | Aspect           | Classification         | Regression              |
    +------------------+------------------------+-------------------------+
    | Output type      | Discrete (categories)  | Continuous (numbers)    |
    | Example question | "Is it spam?"          | "What's the price?"     |
    | Evaluation       | Accuracy, F1-score     | MSE, R-squared          |
    | Algorithms       | Logistic Regression,   | Linear Regression,      |
    |                  | Decision Trees, SVM    | Random Forest, SVR      |
    +------------------+------------------------+-------------------------+
    """)

    interactive_check(
        "Predicting house prices is what type of problem?",
        "regression",
        "House prices are continuous values, not categories"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Unsupervised Learning - Clustering and More
    # =========================================================================
    print_section("4. Unsupervised Learning: Clustering and More")

    print("""
    Common unsupervised learning tasks:

    +-----------------------------------------------------------------------+
    |                          CLUSTERING                                    |
    +-----------------------------------------------------------------------+
    |  Goal: Group similar data points together                              |
    |                                                                        |
    |  Before clustering:              After clustering:                     |
    |       ^                               ^                                |
    |       |  .  . . .                     |  x  x x x    <- Cluster 1      |
    |       | .    .  .                     | x    x  x                      |
    |       |   .                           |   x                            |
    |       |      . .  .                   |      o o  o  <- Cluster 2      |
    |       |    .  .                       |    o  o                        |
    |       +------------>                  +------------>                   |
    |                                                                        |
    |  Algorithms: K-Means, DBSCAN, Hierarchical Clustering                  |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    |                   DIMENSIONALITY REDUCTION                             |
    +-----------------------------------------------------------------------+
    |  Goal: Reduce number of features while preserving information          |
    |                                                                        |
    |  100 features  -->  PCA  -->  10 features (key components)             |
    |                                                                        |
    |  Use cases:                                                            |
    |  - Visualization (reduce to 2D/3D)                                     |
    |  - Remove noise                                                        |
    |  - Speed up training                                                   |
    |                                                                        |
    |  Algorithms: PCA, t-SNE, UMAP                                          |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    |                      ANOMALY DETECTION                                 |
    +-----------------------------------------------------------------------+
    |  Goal: Find unusual/outlier data points                                |
    |                                                                        |
    |       ^                                                                |
    |       |   Normal cluster                                               |
    |       |   . . . . .         X  <-- Anomaly!                            |
    |       |  . . . . . .                                                   |
    |       |   . . . . .                                                    |
    |       +-------------------->                                           |
    |                                                                        |
    |  Use cases: Fraud detection, system failures, quality control          |
    +-----------------------------------------------------------------------+
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: The Machine Learning Pipeline
    # =========================================================================
    print_section("5. The Machine Learning Pipeline")

    print("""
    Every ML project follows a similar pipeline:

    +=========================================================================+
    |                       ML PIPELINE OVERVIEW                              |
    +=========================================================================+

    1. PROBLEM DEFINITION
       |
       v
    2. DATA COLLECTION
       |
       v
    3. DATA EXPLORATION & CLEANING (EDA)
       |
       v
    4. FEATURE ENGINEERING
       |
       v
    5. MODEL SELECTION
       |
       v
    6. TRAINING
       |
       v
    7. EVALUATION
       |
       v
    8. HYPERPARAMETER TUNING
       |
       v
    9. DEPLOYMENT & MONITORING

    +=========================================================================+
    """)

    print("""
    Let's explore each step:

    +-----------------------------------------------------------------------+
    | 1. PROBLEM DEFINITION                                                  |
    +-----------------------------------------------------------------------+
    |    - What are you trying to predict/discover?                          |
    |    - What metric defines success?                                      |
    |    - Is ML the right solution?                                         |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | 2. DATA COLLECTION                                                     |
    +-----------------------------------------------------------------------+
    |    - Gather relevant data (databases, APIs, files)                     |
    |    - More data usually = better models                                 |
    |    - Quality matters more than quantity!                               |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | 3. DATA EXPLORATION & CLEANING (EDA)                                   |
    +-----------------------------------------------------------------------+
    |    - Understand your data (statistics, visualizations)                 |
    |    - Handle missing values                                             |
    |    - Remove duplicates                                                 |
    |    - Fix inconsistencies                                               |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | 4. FEATURE ENGINEERING                                                 |
    +-----------------------------------------------------------------------+
    |    - Select relevant features                                          |
    |    - Create new features from existing ones                            |
    |    - Encode categorical variables                                      |
    |    - Scale/normalize numerical features                                |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | 5-8. MODEL SELECTION, TRAINING, EVALUATION, TUNING                     |
    +-----------------------------------------------------------------------+
    |    - Choose appropriate algorithms                                     |
    |    - Split data (train/validation/test)                                |
    |    - Train models                                                      |
    |    - Evaluate performance                                              |
    |    - Tune hyperparameters                                              |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | 9. DEPLOYMENT & MONITORING                                             |
    +-----------------------------------------------------------------------+
    |    - Deploy model to production                                        |
    |    - Monitor performance over time                                     |
    |    - Retrain as needed (data drift)                                    |
    +-----------------------------------------------------------------------+
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Train/Test/Validation Splits
    # =========================================================================
    print_section("6. Train/Test/Validation Splits")

    print("""
    Why split data?
    ---------------
    We need to evaluate how well our model generalizes to NEW, UNSEEN data!
    If we test on training data, we're just measuring memorization.

    +=========================================================================+
    |                        DATA SPLITTING                                   |
    +=========================================================================+

                           All Available Data (100%)
    +-------------------------------------------------------------------------+
    |                                                                         |
    +-------------------------------------------------------------------------+
                                    |
                                    v
         +---------------------------------------------------------+
         |    Training Set (60-80%)    |  Val (10-20%) | Test (10-20%)|
         +---------------------------------------------------------+
         ^                             ^                ^
         |                             |                |
         Used to train                Used to tune     Used ONCE at
         the model                    hyperparameters  the very end
                                      and select       to report final
                                      best model       performance

    +=========================================================================+
    """)

    print("""
    Purpose of Each Split:

    +------------------+-----------------------------------------------------+
    | Split            | Purpose                                             |
    +------------------+-----------------------------------------------------+
    | Training Set     | Model learns patterns from this data                |
    | Validation Set   | Tune hyperparameters, compare models, early stop   |
    | Test Set         | Final unbiased evaluation (touch only once!)       |
    +------------------+-----------------------------------------------------+

    Common Mistake: Using test set for model selection -> leads to overfitting!
    """)

    # Demonstrate with code
    print("\n    Code Example:")
    print("""
    from sklearn.model_selection import train_test_split

    # First split: separate test set
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Second split: separate validation set
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=0.25, random_state=42
    )

    # Result: 60% train, 20% validation, 20% test
    """)

    # Visual demonstration with NumPy
    np.random.seed(42)
    total_samples = 1000
    data_indices = np.arange(total_samples)

    train_size = int(0.6 * total_samples)
    val_size = int(0.2 * total_samples)
    test_size = total_samples - train_size - val_size

    print(f"\n    With {total_samples} samples:")
    print(f"    - Training:   {train_size} samples (60%)")
    print(f"    - Validation: {val_size} samples (20%)")
    print(f"    - Test:       {test_size} samples (20%)")

    interactive_check(
        "Should you use the test set to tune hyperparameters?",
        "no",
        "Test set is for final evaluation only. Use validation set for tuning!"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Overfitting vs Underfitting
    # =========================================================================
    print_section("7. Overfitting vs Underfitting")

    print("""
    These are the two main problems in machine learning:

    +=========================================================================+
    |                    UNDERFITTING (High Bias)                             |
    +=========================================================================+
    |                                                                         |
    |  Model is TOO SIMPLE to capture the underlying pattern                  |
    |                                                                         |
    |       ^                                                                 |
    |       |  .    .                                                         |
    |   y   | .      .     <-- Data has curve                                 |
    |       |----------------  <-- Model is a flat line (too simple!)         |
    |       |    .      .                                                     |
    |       +----------------------->                                         |
    |                x                                                        |
    |                                                                         |
    |  Symptoms:                                                              |
    |  - Poor performance on BOTH training AND test data                      |
    |  - High training error                                                  |
    |                                                                         |
    |  Causes:                                                                |
    |  - Model too simple                                                     |
    |  - Not enough features                                                  |
    |  - Over-regularization                                                  |
    +=========================================================================+

    +=========================================================================+
    |                     OVERFITTING (High Variance)                         |
    +=========================================================================+
    |                                                                         |
    |  Model is TOO COMPLEX and memorizes training data (including noise)     |
    |                                                                         |
    |       ^                                                                 |
    |       |  .    .                                                         |
    |   y   | .      .                                                        |
    |       |~~~~~~~~~~~   <-- Model fits every point perfectly               |
    |       |    .      .       but won't generalize!                         |
    |       +----------------------->                                         |
    |                x                                                        |
    |                                                                         |
    |  Symptoms:                                                              |
    |  - EXCELLENT performance on training data                               |
    |  - POOR performance on test data (big gap!)                             |
    |                                                                         |
    |  Causes:                                                                |
    |  - Model too complex                                                    |
    |  - Too many features                                                    |
    |  - Not enough training data                                             |
    |  - No regularization                                                    |
    +=========================================================================+

    +=========================================================================+
    |                        GOOD FIT (Just Right)                            |
    +=========================================================================+
    |                                                                         |
    |       ^                                                                 |
    |       |  .    .                                                         |
    |   y   | .      .                                                        |
    |       |   ~~~      <-- Model captures the pattern without memorizing    |
    |       |    .      .                                                     |
    |       +----------------------->                                         |
    |                x                                                        |
    |                                                                         |
    |  Characteristics:                                                       |
    |  - Good performance on BOTH training AND test data                      |
    |  - Small gap between training and test error                            |
    +=========================================================================+
    """)

    print("""
    Visual Comparison of Errors:

    Error
      |                                      UNDERFITTING    OVERFITTING
      |   X                            X     (High Bias)     (High Variance)
      |    X                          X
      |     X--- Training Error ----X
      |      X                      X
      |       X        X  X  X  X  X                         X
      |        X      X          X                          X
      |         X----X--- Test Error ---X    X    X    X   X
      |               GOOD FIT!
      +-------------------------------------------------> Model Complexity
          Simple                                      Complex
    """)

    input("\nPress Enter to continue...")

    print("""
    Solutions:

    +---------------------------+---------------------------+
    | For UNDERFITTING          | For OVERFITTING           |
    +---------------------------+---------------------------+
    | - Use more complex model  | - Use simpler model       |
    | - Add more features       | - Get more training data  |
    | - Reduce regularization   | - Add regularization      |
    | - Remove noise from data  | - Feature selection       |
    | - Train longer            | - Early stopping          |
    |                           | - Dropout (neural nets)   |
    +---------------------------+---------------------------+
    """)

    interactive_check(
        "If your model has high training accuracy but low test accuracy, is it overfitting or underfitting?",
        "overfitting",
        "High train, low test = model memorized training data but can't generalize"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Cross-Validation
    # =========================================================================
    print_section("8. Cross-Validation")

    print("""
    Problem with simple train/test split:
    - Results depend on how data is split
    - Might get lucky/unlucky with the split
    - Wastes data (some data never used for training)

    Solution: CROSS-VALIDATION

    +=========================================================================+
    |                       K-FOLD CROSS-VALIDATION                           |
    +=========================================================================+

    Idea: Rotate which part of data is used for validation

    Example: 5-Fold Cross-Validation

    All Data: [====================================================]

    Fold 1:   [VALID] [Train] [Train] [Train] [Train]  -> Score 1
    Fold 2:   [Train] [VALID] [Train] [Train] [Train]  -> Score 2
    Fold 3:   [Train] [Train] [VALID] [Train] [Train]  -> Score 3
    Fold 4:   [Train] [Train] [Train] [VALID] [Train]  -> Score 4
    Fold 5:   [Train] [Train] [Train] [Train] [VALID]  -> Score 5

    Final Score = Average(Score 1, Score 2, Score 3, Score 4, Score 5)

    +=========================================================================+
    """)

    print("""
    Benefits of Cross-Validation:
    +------------------------------------------------------------------+
    | 1. More reliable estimate of model performance                   |
    | 2. Uses all data for both training and validation (at some point)|
    | 3. Gives confidence interval (standard deviation of scores)      |
    | 4. Reduces variance in evaluation                                |
    +------------------------------------------------------------------+

    Common choices for K:
    - K = 5:  Good balance (most common)
    - K = 10: More reliable, but slower
    - K = N:  Leave-One-Out CV (LOOCV) - used for small datasets
    """)

    print("\n    Code Example:")
    print("""
    from sklearn.model_selection import cross_val_score
    from sklearn.linear_model import LogisticRegression

    model = LogisticRegression()

    # 5-fold cross-validation
    scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')

    print(f"Scores: {scores}")
    print(f"Mean: {scores.mean():.3f} (+/- {scores.std()*2:.3f})")
    """)

    # Simulate cross-validation results
    np.random.seed(42)
    simulated_scores = np.random.normal(0.85, 0.03, 5)
    print(f"\n    Simulated 5-Fold CV Results:")
    print(f"    Scores: {simulated_scores.round(3)}")
    print(f"    Mean:   {simulated_scores.mean():.3f} (+/- {simulated_scores.std()*2:.3f})")

    input("\nPress Enter to continue...")

    print("""
    Other Cross-Validation Strategies:

    +-----------------------------------------------------------------------+
    | Stratified K-Fold                                                      |
    +-----------------------------------------------------------------------+
    | - Maintains class distribution in each fold                            |
    | - Important for imbalanced datasets                                    |
    |                                                                        |
    | Example: If 10% of data is positive class                              |
    |          Each fold will also have ~10% positive class                  |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | Time Series Split                                                      |
    +-----------------------------------------------------------------------+
    | - For time-ordered data                                                |
    | - Training always precedes validation (no future data leakage)         |
    |                                                                        |
    | Fold 1: [Train] --> [Valid]                                            |
    | Fold 2: [Train -------] --> [Valid]                                    |
    | Fold 3: [Train ----------------] --> [Valid]                           |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | Nested Cross-Validation                                                |
    +-----------------------------------------------------------------------+
    | - Outer loop: Estimate model performance                               |
    | - Inner loop: Hyperparameter tuning                                    |
    | - Provides unbiased estimate when tuning hyperparameters               |
    +-----------------------------------------------------------------------+
    """)

    interactive_check(
        "In 5-fold CV, how many times is each data point used for validation?",
        "1",
        "Each point is in the validation fold exactly once"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Bias-Variance Tradeoff
    # =========================================================================
    print_section("9. Bias-Variance Tradeoff")

    print("""
    Understanding prediction error:

    +=========================================================================+
    |              TOTAL ERROR = BIAS^2 + VARIANCE + NOISE                    |
    +=========================================================================+

    +-----------------------------------------------------------------------+
    | BIAS (Systematic Error)                                                |
    +-----------------------------------------------------------------------+
    |                                                                        |
    |  - Error from wrong assumptions in the model                           |
    |  - How far off the average prediction is from truth                    |
    |  - HIGH BIAS = Underfitting                                            |
    |                                                                        |
    |  Example: Using linear model for curved data                           |
    |                                                                        |
    |  Analogy: Aiming consistently to the left of target                    |
    |              Target                                                    |
    |               (O)                                                      |
    |           x x x        <-- All shots miss to the left                  |
    |           x x x            but grouped together (low variance)         |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | VARIANCE (Sensitivity)                                                 |
    +-----------------------------------------------------------------------+
    |                                                                        |
    |  - Error from sensitivity to small fluctuations in training data       |
    |  - How much predictions vary across different training sets            |
    |  - HIGH VARIANCE = Overfitting                                         |
    |                                                                        |
    |  Example: Complex model that fits noise in each training set           |
    |                                                                        |
    |  Analogy: Shots scattered all over                                     |
    |           x    Target    x                                             |
    |              x (O) x                                                   |
    |           x         x   <-- Shots all over the place                   |
    |               x                (high variance)                         |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | IRREDUCIBLE ERROR (Noise)                                              |
    +-----------------------------------------------------------------------+
    |                                                                        |
    |  - Inherent randomness in the data                                     |
    |  - Cannot be reduced by any model                                      |
    |  - Sets the floor for error                                            |
    +-----------------------------------------------------------------------+
    """)

    print("""
    The Tradeoff Visualized:

    Error
      |
      |\\                                    /
      | \\  Total Error                    /
      |  \\                              /
      |   \\                            /
      |    \\                         /
      |     \\  __________          /
      |      \\/          \\________/  Variance
      |       |                       (increases with complexity)
      |       |
      |  Bias |____________________________
      |       (decreases with complexity)
      |
      +----------------------------------------> Model Complexity
          Simple                        Complex

                      ^
                      |
              Sweet spot: optimal complexity
              (minimum total error)
    """)

    input("\nPress Enter to continue...")

    print("""
    Practical Implications:

    +-----------------------------------------------------------------------+
    | Model Type      | Typical Bias | Typical Variance | Example           |
    +-----------------------------------------------------------------------+
    | Simple models   | High         | Low              | Linear regression |
    | Complex models  | Low          | High             | Deep neural nets  |
    +-----------------------------------------------------------------------+

    Strategies to Balance:

    +-----------------------------------------------------------------------+
    | Strategy             | Effect on Bias    | Effect on Variance         |
    +-----------------------------------------------------------------------+
    | Add more features    | Decreases         | Increases                  |
    | More training data   | No change         | Decreases                  |
    | Regularization       | Increases         | Decreases                  |
    | Simpler model        | Increases         | Decreases                  |
    | Ensemble methods     | Slight increase   | Decreases significantly    |
    +-----------------------------------------------------------------------+

    Key Insight:
    - Can't minimize both bias and variance simultaneously
    - Goal: Find the sweet spot that minimizes TOTAL error
    - More data helps reduce variance without increasing bias!
    """)

    interactive_check(
        "Getting more training data primarily helps reduce what: bias or variance?",
        "variance",
        "More data helps the model generalize better, reducing sensitivity to training set"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Hands-on Demo
    # =========================================================================
    print_section("10. Hands-on Demo: Seeing Overfitting in Action")

    print("""
    Let's see overfitting happen with polynomial regression!

    We'll fit polynomials of increasing degree to the same data.
    """)

    np.random.seed(42)

    # Generate data: y = sin(x) + noise
    n_samples = 20
    X = np.linspace(0, 2*np.pi, n_samples)
    y_true = np.sin(X)
    y = y_true + np.random.normal(0, 0.3, n_samples)

    print(f"\n    Generated {n_samples} data points from: y = sin(x) + noise")

    # Fit polynomials of different degrees
    degrees = [1, 3, 9, 15]

    print("\n    Fitting polynomials of different degrees...")
    print("\n    +----------+----------------+----------------+")
    print("    | Degree   | Train Error    | Description    |")
    print("    +----------+----------------+----------------+")

    for degree in degrees:
        # Create polynomial features
        X_poly = np.column_stack([X**i for i in range(degree + 1)])

        # Fit using normal equation
        theta = np.linalg.lstsq(X_poly, y, rcond=None)[0]

        # Predict on training data
        y_pred = X_poly @ theta
        train_mse = np.mean((y - y_pred)**2)

        # Determine fit quality
        if degree == 1:
            desc = "Underfitting"
        elif degree == 3:
            desc = "Good fit"
        elif degree == 9:
            desc = "Slight overfit"
        else:
            desc = "Overfitting!"

        print(f"    | {degree:8} | {train_mse:14.4f} | {desc:14} |")

    print("    +----------+----------------+----------------+")

    print("""
    Notice:
    - Training error keeps decreasing with higher degrees
    - But higher degrees don't always mean better generalization!
    - The degree-15 polynomial has near-zero training error but would
      perform terribly on new data (it memorized the noise!)

    ASCII Visualization of fits:

    Degree 1 (Underfitting):       Degree 3 (Good fit):
          |      __                      |      __
          |   __/                        |    /    \\
          | /                            |  /        \\
          |/      .  .  .                | /  .    .  .\\
          |   . . .                      |   . .        .
          +------------->                +------------->

    Degree 15 (Overfitting):
          |     /-\\  /\\
          |   /    \\/  \\
          | /    .   .   \\
          |   .       .
          |.              .
          +--------------->
          (Wiggles through every point!)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. TYPES OF ML:
       * Supervised: Labeled data (classification, regression)
       * Unsupervised: No labels (clustering, dimensionality reduction)
       * Reinforcement: Learn from rewards/penalties

    2. ML PIPELINE:
       Problem -> Data -> Cleaning -> Features -> Model -> Evaluate -> Deploy

    3. DATA SPLITS:
       * Training set: Learn from this data
       * Validation set: Tune hyperparameters
       * Test set: Final evaluation (use only once!)

    4. OVERFITTING vs UNDERFITTING:
       * Underfitting: Model too simple (high bias)
       * Overfitting: Model too complex (high variance)
       * Goal: Find the right balance!

    5. CROSS-VALIDATION:
       * More reliable evaluation
       * K-fold CV splits data K ways, rotates validation set
       * Reports mean and standard deviation of performance

    6. BIAS-VARIANCE TRADEOFF:
       * Total Error = Bias^2 + Variance + Noise
       * Can't minimize both simultaneously
       * More data helps reduce variance
       * Regularization increases bias, decreases variance

    Next Steps:
    -> Complete exercises/01_ml_overview_exercises.py
    -> Move on to Lesson 2: Linear Regression
    """)

    print("\n" + "=" * 70)
    print("  Congratulations! You've completed ML Basics Lesson 1!")
    print("=" * 70)

if __name__ == "__main__":
    main()
