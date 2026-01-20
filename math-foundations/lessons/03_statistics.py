#!/usr/bin/env python3
"""
=============================================================================
MATH FOUNDATIONS - LESSON 3: Statistics and Probability for ML
=============================================================================
Interactive lesson covering descriptive statistics, probability, and distributions.

Run this file: python 03_statistics.py

Note: This lesson uses NumPy for demonstrations.
Install if needed: pip install numpy
=============================================================================
"""

import numpy as np
from collections import Counter

def print_section(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def interactive_check(question, correct_answer, hint=""):
    """Interactive quiz function"""
    print(f"\n🤔 QUICK CHECK: {question}")
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == str(correct_answer).lower():
        print("✅ Correct! Great job!")
        return True
    else:
        print(f"❌ Not quite. The answer is: {correct_answer}")
        if hint:
            print(f"   💡 Hint: {hint}")
        return False

def main():
    print_section("MATH LESSON 3: Statistics and Probability")

    print("""
    Welcome to Statistics and Probability for Machine Learning!

    ML is fundamentally about learning from data, and statistics helps
    us understand, describe, and make predictions from data.

    In this lesson, you'll learn:
    • Descriptive statistics (mean, median, variance, std)
    • Probability basics
    • Probability distributions (Normal, Bernoulli, etc.)
    • Bayes' Theorem
    • Maximum Likelihood Estimation
    • Why this matters for ML

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Descriptive Statistics
    # =========================================================================
    print_section("1. Descriptive Statistics")

    print("""
    Descriptive statistics SUMMARIZE data.

    Measures of Central Tendency:
    • Mean (average)
    • Median (middle value)
    • Mode (most frequent value)
    """)

    # Sample data
    data = np.array([23, 25, 27, 28, 29, 30, 31, 32, 35, 90])

    mean = np.mean(data)
    median = np.median(data)
    mode = Counter(data).most_common(1)[0][0]

    print(f"    Data: {list(data)}")
    print()
    print(f"    Mean:   Σx / n = {np.sum(data)} / {len(data)} = {mean}")
    print(f"    Median: Middle value = {median}")
    print(f"    Mode:   Most frequent = {mode}")

    print("""

    Notice: The mean (35.0) is pulled up by the outlier (90).
    The median (29.5) is more robust to outliers!

    When to use which:
    • Mean: Symmetric data, no outliers
    • Median: Skewed data or with outliers
    • Mode: Categorical data
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Measures of Spread
    # =========================================================================
    print_section("2. Measures of Spread")

    print("""
    How spread out is the data?

    • Range: max - min
    • Variance: Average squared deviation from mean
    • Standard Deviation: Square root of variance
    • Interquartile Range (IQR): Q3 - Q1
    """)

    data = np.array([2, 4, 4, 4, 5, 5, 7, 9])

    range_val = np.max(data) - np.min(data)
    variance = np.var(data)  # Population variance
    std = np.std(data)
    q1, q3 = np.percentile(data, [25, 75])
    iqr = q3 - q1

    print(f"    Data: {list(data)}")
    print(f"    Mean: {np.mean(data)}")
    print()
    print(f"    Range: {np.max(data)} - {np.min(data)} = {range_val}")
    print()
    print("    Variance formula: σ² = Σ(x - μ)² / n")

    deviations = data - np.mean(data)
    squared_dev = deviations ** 2
    print(f"    Deviations from mean: {deviations}")
    print(f"    Squared deviations: {squared_dev}")
    print(f"    Variance: {np.sum(squared_dev)} / {len(data)} = {variance}")
    print()
    print(f"    Standard Deviation: √{variance:.2f} = {std:.2f}")
    print()
    print(f"    Q1 (25th percentile): {q1}")
    print(f"    Q3 (75th percentile): {q3}")
    print(f"    IQR: {q3} - {q1} = {iqr}")

    print("""

    Note: Sample variance uses (n-1) instead of n (Bessel's correction)
    np.var(data, ddof=1) for sample variance
    """)

    interactive_check(
        "If σ = 5, what is σ² (variance)?",
        "25",
        "Variance = (standard deviation)²")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Probability Basics
    # =========================================================================
    print_section("3. Probability Basics")

    print("""
    Probability measures the likelihood of an event.

    Range: 0 ≤ P(A) ≤ 1
    • P(A) = 0: Impossible
    • P(A) = 1: Certain

    Basic Rules:
    • P(not A) = 1 - P(A)
    • P(A or B) = P(A) + P(B) - P(A and B)
    • P(A and B) = P(A) × P(B|A)
    """)

    print("""
    Example: Rolling a die

    P(rolling a 4) = 1/6 ≈ 0.167
    P(rolling even) = P(2 or 4 or 6) = 3/6 = 0.5
    P(rolling ≤ 3) = P(1 or 2 or 3) = 3/6 = 0.5

    P(rolling 4 OR 5) = 1/6 + 1/6 = 2/6 ≈ 0.333

    Independent Events:
    P(rolling 4 twice in a row) = 1/6 × 1/6 = 1/36 ≈ 0.028
    """)

    print("""

    Conditional Probability:
    P(A|B) = Probability of A given that B occurred

    P(A|B) = P(A and B) / P(B)

    Example:
    • Bag has 3 red, 2 blue balls
    • Draw one ball (don't replace)
    • P(2nd is red | 1st was red) = 2/4 = 0.5
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Probability Distributions
    # =========================================================================
    print_section("4. Probability Distributions")

    print("""
    A probability distribution describes how probabilities are distributed
    over possible values.

    Discrete Distributions:
    • Bernoulli: Single yes/no outcome
    • Binomial: Number of successes in n trials
    • Poisson: Count of events in fixed interval

    Continuous Distributions:
    • Uniform: All values equally likely
    • Normal (Gaussian): Bell curve
    • Exponential: Time between events
    """)

    print("""

    4.1 Bernoulli Distribution
    --------------------------
    Single trial with probability p of success.

    P(X = 1) = p
    P(X = 0) = 1 - p

    Example: Coin flip (p = 0.5)
    """)

    p = 0.5
    print(f"    Bernoulli(p={p})")
    print(f"    P(X=1) = {p}")
    print(f"    P(X=0) = {1-p}")
    print(f"    Mean = p = {p}")
    print(f"    Variance = p(1-p) = {p*(1-p)}")

    print("""

    4.2 Binomial Distribution
    -------------------------
    Number of successes in n independent Bernoulli trials.

    P(X = k) = C(n,k) × p^k × (1-p)^(n-k)

    Example: 10 coin flips, probability of exactly 6 heads
    """)

    from math import comb, factorial

    n = 10
    k = 6
    p = 0.5

    prob = comb(n, k) * (p ** k) * ((1-p) ** (n-k))
    print(f"    n = {n} flips, p = {p}")
    print(f"    P(X = {k}) = C({n},{k}) × {p}^{k} × {1-p}^{n-k}")
    print(f"             = {comb(n,k)} × {p**k:.4f} × {(1-p)**(n-k):.4f}")
    print(f"             = {prob:.4f}")
    print(f"    Mean = np = {n*p}")
    print(f"    Variance = np(1-p) = {n*p*(1-p)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Normal Distribution
    # =========================================================================
    print_section("5. The Normal (Gaussian) Distribution")

    print("""
    The most important distribution in ML!

    PDF: f(x) = (1 / √(2πσ²)) × e^(-(x-μ)²/(2σ²))

    Parameters:
    • μ (mu): Mean (center)
    • σ (sigma): Standard deviation (spread)

    Written as: X ~ N(μ, σ²)

    Properties:
    • Symmetric bell curve
    • 68-95-99.7 rule (within 1, 2, 3 std devs)
    """)

    print("""
    The 68-95-99.7 Rule:

           2.1%   13.6%   34.1%   34.1%   13.6%   2.1%
           ←─────────────────────────────────────────→
                        ╱╲
                      ╱    ╲
                    ╱        ╲
                  ╱            ╲
                ╱                ╲
           ───╱──────────────────╲───
            -3σ  -2σ  -1σ   μ   1σ   2σ   3σ

    • 68% of data falls within μ ± 1σ
    • 95% of data falls within μ ± 2σ
    • 99.7% of data falls within μ ± 3σ
    """)

    # Generate normal data and verify
    np.random.seed(42)
    data = np.random.normal(100, 15, 10000)  # μ=100, σ=15

    within_1std = np.mean(np.abs(data - 100) <= 15) * 100
    within_2std = np.mean(np.abs(data - 100) <= 30) * 100
    within_3std = np.mean(np.abs(data - 100) <= 45) * 100

    print(f"    Generated 10,000 samples from N(100, 15²)")
    print(f"    Within 1σ: {within_1std:.1f}% (expected ~68%)")
    print(f"    Within 2σ: {within_2std:.1f}% (expected ~95%)")
    print(f"    Within 3σ: {within_3std:.1f}% (expected ~99.7%)")

    print("""

    ML Applications:
    • Feature normalization (standardization)
    • Gaussian Naive Bayes
    • Regularization (prior in Bayesian)
    • VAEs (latent space)
    """)

    interactive_check(
        "In N(0,1), what % of data is within ±2σ?",
        "95",
        "The 68-95-99.7 rule")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Z-Scores and Standardization
    # =========================================================================
    print_section("6. Z-Scores and Standardization")

    print("""
    A Z-score tells how many standard deviations from the mean.

    Formula: z = (x - μ) / σ

    Standardization converts data to mean=0, std=1.
    This is ESSENTIAL for many ML algorithms!

    Why standardize?
    • Makes features comparable
    • Helps gradient descent converge faster
    • Required by many algorithms (SVM, KNN, PCA)
    """)

    # Example
    heights = np.array([160, 165, 170, 175, 180, 185, 190])
    mean_h = np.mean(heights)
    std_h = np.std(heights)
    z_scores = (heights - mean_h) / std_h

    print(f"    Heights: {list(heights)} cm")
    print(f"    Mean: {mean_h:.1f} cm")
    print(f"    Std: {std_h:.1f} cm")
    print()
    print("    Height    Z-Score    Interpretation")
    print("    " + "-" * 45)

    for h, z in zip(heights, z_scores):
        if abs(z) < 1:
            interp = "Average"
        elif z < -1:
            interp = "Below average"
        else:
            interp = "Above average"
        print(f"    {h:6}    {z:+7.2f}    {interp}")

    print("""

    In sklearn:
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Bayes' Theorem
    # =========================================================================
    print_section("7. Bayes' Theorem")

    print("""
    Bayes' Theorem relates conditional probabilities:

                       P(B|A) × P(A)
    P(A|B) = ─────────────────────────────
                         P(B)

    Terms:
    • P(A|B): Posterior - what we want to find
    • P(B|A): Likelihood - probability of evidence given hypothesis
    • P(A): Prior - initial belief about hypothesis
    • P(B): Evidence - total probability of evidence
    """)

    print("""
    Example: Medical Test

    • Disease affects 1% of population: P(Disease) = 0.01
    • Test is 99% accurate for sick people: P(Positive|Disease) = 0.99
    • Test has 5% false positive rate: P(Positive|No Disease) = 0.05

    Question: If you test positive, what's the probability you're sick?
    """)

    # Calculate using Bayes' theorem
    p_disease = 0.01
    p_no_disease = 0.99
    p_pos_given_disease = 0.99
    p_pos_given_no_disease = 0.05

    # P(Positive) = P(Pos|Disease)P(Disease) + P(Pos|No Disease)P(No Disease)
    p_positive = (p_pos_given_disease * p_disease +
                  p_pos_given_no_disease * p_no_disease)

    # P(Disease|Positive) = P(Pos|Disease) × P(Disease) / P(Positive)
    p_disease_given_positive = (p_pos_given_disease * p_disease) / p_positive

    print(f"""
    Solution:

    P(Positive) = P(Pos|Disease)×P(Disease) + P(Pos|No Disease)×P(No Disease)
                = {p_pos_given_disease} × {p_disease} + {p_pos_given_no_disease} × {p_no_disease}
                = {p_positive:.4f}

    P(Disease|Positive) = P(Pos|Disease) × P(Disease) / P(Positive)
                        = {p_pos_given_disease} × {p_disease} / {p_positive:.4f}
                        = {p_disease_given_positive:.4f}
                        ≈ {p_disease_given_positive*100:.1f}%

    Surprising! Even with a positive test, there's only ~{p_disease_given_positive*100:.0f}% chance
    of having the disease! This is because the disease is rare (low prior).
    """)

    print("""
    ML Applications:
    • Naive Bayes classifier
    • Bayesian inference
    • Spam filtering
    • A/B testing analysis
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Maximum Likelihood Estimation
    # =========================================================================
    print_section("8. Maximum Likelihood Estimation (MLE)")

    print("""
    MLE finds parameters that make the observed data most probable.

    Idea: Given data, find θ that maximizes P(data | θ)

    Steps:
    1. Define likelihood function L(θ) = P(data | θ)
    2. Take log: log L(θ) (easier to work with)
    3. Find θ that maximizes log L(θ)
    4. Usually set derivative = 0 and solve
    """)

    print("""
    Example: Estimating probability from coin flips

    Data: 7 heads, 3 tails (10 flips)
    Question: What's the most likely value of p (probability of heads)?

    Likelihood: L(p) = p^7 × (1-p)^3
    Log-likelihood: log L(p) = 7 log(p) + 3 log(1-p)

    Take derivative and set to 0:
    d/dp [log L(p)] = 7/p - 3/(1-p) = 0
    7/p = 3/(1-p)
    7(1-p) = 3p
    7 - 7p = 3p
    7 = 10p
    p = 0.7

    MLE estimate: p = 7/10 = 0.7

    General formula: p = (number of heads) / (total flips)
    """)

    print("""
    ML Applications:
    • Linear regression (minimizing MSE = MLE with Gaussian noise)
    • Logistic regression (maximizing likelihood)
    • Neural network training (cross-entropy loss)
    • GMMs (Gaussian Mixture Models)
    """)

    interactive_check(
        "If we flip a coin 100 times and get 60 heads, MLE for p is?",
        "0.6",
        "MLE for coin flip: p = heads / total")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Covariance and Correlation
    # =========================================================================
    print_section("9. Covariance and Correlation")

    print("""
    Covariance measures how two variables vary together.

    Formula: Cov(X, Y) = E[(X - μₓ)(Y - μᵧ)]

    • Cov > 0: Variables increase together
    • Cov < 0: One increases as other decreases
    • Cov = 0: No linear relationship

    Problem: Covariance depends on scale of variables.
    """)

    print("""
    Correlation (Pearson's r) normalizes covariance:

    r = Cov(X, Y) / (σₓ × σᵧ)

    Range: -1 ≤ r ≤ 1
    • r = 1: Perfect positive correlation
    • r = -1: Perfect negative correlation
    • r = 0: No linear correlation
    """)

    # Example
    np.random.seed(42)
    x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    y = 2 * x + np.random.normal(0, 1, 10)  # y ≈ 2x with noise

    cov_xy = np.cov(x, y)[0, 1]
    corr_xy = np.corrcoef(x, y)[0, 1]

    print(f"    X: {list(x)}")
    print(f"    Y: {[f'{yi:.1f}' for yi in y]}")
    print()
    print(f"    Covariance: {cov_xy:.2f}")
    print(f"    Correlation: {corr_xy:.3f}")
    print("    (Strong positive correlation)")

    print("""

    ML Applications:
    • Feature selection (remove highly correlated features)
    • PCA uses covariance matrix
    • Understanding data relationships
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Why Statistics Matters for ML
    # =========================================================================
    print_section("10. Statistics in Machine Learning")

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │              STATISTICS IN ML WORKFLOW                     │
    ├────────────────────────────────────────────────────────────┤
    │                                                            │
    │  1. DATA EXPLORATION                                       │
    │     • Descriptive stats reveal data characteristics        │
    │     • Identify outliers, distributions, relationships      │
    │                                                            │
    │  2. PREPROCESSING                                          │
    │     • Standardization (z-scores)                           │
    │     • Normalization                                        │
    │                                                            │
    │  3. MODEL SELECTION                                        │
    │     • Probabilistic models (Naive Bayes, GMM)              │
    │     • Loss functions derived from MLE                      │
    │                                                            │
    │  4. TRAINING                                               │
    │     • Cross-entropy loss ← probability                     │
    │     • Regularization ← Bayesian priors                     │
    │                                                            │
    │  5. EVALUATION                                             │
    │     • Confidence intervals                                 │
    │     • Statistical significance testing                     │
    │                                                            │
    │  6. INTERPRETATION                                         │
    │     • Feature importance                                   │
    │     • Uncertainty quantification                           │
    │                                                            │
    └────────────────────────────────────────────────────────────┘
    """)

    print("""
    Common Loss Functions and Their Statistical Origins:

    • MSE Loss ← MLE with Gaussian noise assumption
    • Cross-Entropy ← MLE for classification
    • L2 Regularization ← Gaussian prior (MAP estimation)
    • L1 Regularization ← Laplace prior (MAP estimation)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Descriptive Statistics:
       • Mean, Median, Mode (central tendency)
       • Variance, Std, IQR (spread)
       • Use median for skewed/outlier data

    2. Probability:
       • P(A) is between 0 and 1
       • P(A|B) = P(A and B) / P(B)
       • Independent events: P(A and B) = P(A) × P(B)

    3. Distributions:
       • Bernoulli: Single binary outcome
       • Binomial: Count of successes
       • Normal: Bell curve, 68-95-99.7 rule

    4. Z-Scores and Standardization:
       • z = (x - μ) / σ
       • Essential preprocessing for many ML algorithms

    5. Bayes' Theorem:
       • P(A|B) = P(B|A) × P(A) / P(B)
       • Posterior = (Likelihood × Prior) / Evidence

    6. Maximum Likelihood:
       • Find parameters that maximize P(data | θ)
       • Basis for many ML loss functions

    7. Correlation:
       • Pearson r: -1 to 1
       • Measures linear relationship strength

    Essential NumPy Functions:
    • np.mean(), np.median()
    • np.var(), np.std()
    • np.percentile()
    • np.cov(), np.corrcoef()
    • np.random.normal()

    You've completed the Math Foundations module!
    → Move on to ML Basics
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Math Lesson 3!")
    print("=" * 60)

if __name__ == "__main__":
    main()
