# 6-Week Dual-Track Study Plan: Amazon AI Engineering & HRT Quantitative Researcher

> **Target Roles:** Amazon AI Engineering · Hudson River Trading (HRT) Quantitative Researcher (Algorithm Developer)  
> **Timeline:** 6 Weeks (42 Days) · **Coding Core:** Blind 75 (Pattern-First) · **Method:** Derive-Then-Simulate + Time-Boxed Spaced Repetition

---

## Executive Overview & Dual-Track Strategy

Preparing simultaneously for **Amazon AI Engineering** and **HRT Quantitative Researcher (Algorithm Developer)** requires balancing two distinct evaluation bars on a tight 6-week timeline:

1. **Shared Coding Core (Blind 75):** Because your timeline is under 6 weeks, **Blind 75** is the optimal coding list—completing 75 problems with genuine pattern mastery beats half-finishing NeetCode 150. Time-box every attempt to **20–30 minutes**, narrate Big-O complexity out loud, and re-solve missed problems from scratch 3–5 days later.
2. **Amazon AI Engineering Track:** Coding acts as a bar-raiser gate, while **ML System Design**, **applied ML/DL mechanics**, **A/B testing & statistics**, and **Amazon Leadership Principles (LPs)** carry heavier weight in leveling.
3. **HRT Quantitative Researcher Track:** HRT filters far more heavily on **probability, expected value, statistics, time-series rigor, and mathematical reasoning** than on standard LeetCode. Every brainteaser should be solved analytically on paper *and* verified with a 20-line NumPy Monte Carlo script (**Derive-Then-Simulate**).
4. **One Modular Portfolio Project:** Build one **Rust (NautilusTrader) + Python** trading/research codebase and present it differently to each employer—highlighting **causal regime detection, alpha/execution separation, and anti-overfitting proof** for HRT, and **end-to-end ML pipeline architecture, latency/throughput engineering, and automated evaluation** for Amazon.

---

## Part 1: Core Concepts & Referenced Materials

### 1.1 Shared Coding & Systems Foundation
| Pillar | Core Concepts | Primary Materials |
| :--- | :--- | :--- |
| **Algorithmic Patterns** | Arrays & Hashing, Two Pointers, Sliding Window, Binary Search, Linked Lists, Trees (DFS/BFS), Tries, Heaps, Backtracking, Graphs (Topo Sort / Union-Find), 1-D/2-D DP, Intervals, Bit Manipulation | **Blind 75** (NeetCode.io), **AlgoMonster Python 3 Templates**, `blind-75-study-sheet.md` |
| **Quant & Timed Coding** | Combinatorics, numerical methods, simulation, ring buffers, limit order book data structures | **Project Euler**, **CodeSignal** timed drills, LeetCode |

### 1.2 Amazon AI Engineering Track
| Pillar | Core Concepts | Primary Materials |
| :--- | :--- | :--- |
| **Stats & A/B Testing** | Conditional probability, Bayes' theorem, power analysis, p-hacking, sequential peeking, distribution assumptions | **GeeksforGeeks** (glossary only), **StatQuest** (intuition & math) |
| **ML & Deep Learning Mechanics** | Bias-variance tradeoff, L1/L2 regularization geometry, MSE/MAE/Huber losses, Precision/Recall/AUC-ROC, vanishing gradients, Transformer attention scaling ($\sqrt{d_k}$), severe class imbalance, production data drift | **Dive into Deep Learning (D2L.ai)**, **StatQuest** |
| **ML System Design** | End-to-end architecture trade-offs, latency vs. throughput, feature stores, offline vs. online evaluation, LLM/RAG pipelines | **Designing Machine Learning Systems** (Chip Huyen) |
| **Behavioral (LPs)** | Customer Obsession, Ownership, Dive Deep, Bias for Action, Deliver Results, Have Backbone; Disagree and Commit | Amazon STAR stories (quantified impact + trade-offs) |

### 1.3 HRT Quantitative Researcher Track
| Pillar | Core Concepts | Primary Materials |
| :--- | :--- | :--- |
| **Probability & Expected Value** | Linearity of expectation, symmetry, first-step conditioning, stopping times, Markov chains, Law of Total Expectation & Variance | *A Practical Guide to Quantitative Finance Interviews* (Xinfeng Zhou), *Heard on the Street* (Timothy Crack), *Fifty Challenging Problems in Probability* (Mosteller) |
| **Statistics & Time Series** | Signal-to-noise ratio, regression diagnostics, HAC (Newey-West) standard errors, look-ahead bias, survivorship bias, non-stationary regimes, Purged & Embargoed CV, Deflated Sharpe Ratio, Information Coefficient (IC) | *Elements of Statistical Learning* (selected chapters), *Advances in Financial Machine Learning* (Marcos López de Prado) |
| **Market Microstructure** | Limit Order Book (LOB) mechanics, bid-ask spread, queue-position modeling, order book imbalance (OBI), trade flow toxicity, alpha decay curves, Avellaneda-Stoikov market making, Alpha vs. Execution separation | *Algorithmic and High-Frequency Trading* (Cartea, Jaimungal, Penalva) |
| **Exploratory Data Analysis (EDA)** | Timed 45–60 min Python notebook drills: cleaning messy financial/time-series data, handling missing values without look-ahead bias, building a defensible baseline | Raw L2/L3 tick or OHLCV datasets in Jupyter/Python |

---

## Part 2: 6-Week Dual-Track Study Roadmap

> **Weekly Time Budget (~24–28 hrs/week):** ~8 hrs Blind 75 Coding · ~7 hrs HRT Probability/Stats/Microstructure · ~6 hrs Amazon ML/System Design/LPs · ~5 hrs Modular Portfolio Project & Timed Drills.

### Week 1: Core Data Structures, Probability Foundations & Causal Framing
* **Blind 75 (14 problems):** Arrays & Hashing (8), Two Pointers (3), Stack (1), Binary Search (2).
* **HRT Quant:** Chapters 1–2 of Xinfeng Zhou & Mosteller — Linearity of expectation, symmetry, conditional probability, Bayes' theorem. Solve 10 problems on paper + verify each with a 20-line NumPy Monte Carlo script.
* **Amazon AI:** GeeksforGeeks quick pass to map weak spots; StatQuest on Bias-Variance, L1/L2 geometry, and Precision/Recall/AUC-ROC. Draft 2 Amazon LP STAR stories (*Dive Deep*, *Ownership*).
* **Portfolio Project:** Set up the Rust/NautilusTrader + Python skeleton. Define clean separation between **Alpha Layer** and **Execution Layer (VWAP)**.

### Week 2: Sliding Window, Linked Lists, Trees & Conditioning / Markov Chains
* **Blind 75 (15 problems):** Sliding Window (4), Linked List (6), Trees Part 1 (5: Invert, Max Depth, Same, Subtree, LCA).
* **HRT Quant:** Conditioning on the first step, stopping times, absorption probabilities, Law of Total Expectation & Variance. Timed 45-min Python EDA drill on a messy time-series dataset (strictly no look-ahead bias).
* **Amazon AI:** *Dive into Deep Learning* — Backpropagation, vanishing/exploding gradients, Adam/SGD, and regularization. *Designing ML Systems* Ch. 1–3 (training vs. serving, data distributions).
* **Portfolio Project:** Implement **strictly causal regime detection** (HMM or Kalman filter using only filtered state $P(S_t \mid y_{1:t})$, never smoothed $P(S_t \mid y_{1:T})$).

### Week 3: Advanced Trees, Tries, Heaps & Time-Series Rigor
* **Blind 75 (13 problems):** Trees Part 2 (6: Level Order, Validate BST, Kth Smallest, Construct, Max Path Sum, Serialize), Tries (3), Heap (1), Backtracking (2).
* **HRT Quant:** *Advances in Financial Machine Learning* (López de Prado) — Look-ahead bias, survivorship bias, Purged & Embargoed Cross-Validation, Information Coefficient (IC) with HAC standard errors.
* **Amazon AI:** Transformer architecture & scaled dot-product attention ($\frac{QK^T}{\sqrt{d_k}}$), A/B testing pitfalls (p-hacking, power analysis, sequential peeking). Draft 2 more LP stories (*Bias for Action*, *Deliver Results*).
* **Portfolio Project:** Implement 3 orthogonal alpha strategies (cointegrated pair trading, opening-gap reversion, intraday momentum) + Bayesian regime-switching / contextual bandit allocator (no RLHF!).

### Week 4: Graphs, Market Microstructure & ML System Design
* **Blind 75 (12 problems):** Graphs (6: Islands, Clone, Pacific Atlantic, Course Schedule, Connected Components, Valid Tree), Advanced Graphs (1: Alien Dictionary), Greedy (2), Math & Geometry (3).
* **HRT Quant:** *Algorithmic and High-Frequency Trading* (Cartea et al.) — Limit Order Book dynamics, bid-ask spread, order book imbalance, trade flow toxicity, alpha decay curves, Avellaneda-Stoikov intuition. CodeSignal timed drill.
* **Amazon AI:** *Designing Machine Learning Systems* — Feature stores, latency vs. throughput trade-offs, severe class imbalance, production data drift, and LLM/RAG pipeline architecture.
* **Portfolio Project:** Run Purged & Embargoed CV, compute **Deflated Sharpe Ratio**, and measure slippage/impact in the Execution Layer.

### Week 5: Dynamic Programming, Intervals, Bits & Mock Interviews
* **Blind 75 (17 problems):** 1-D DP (10), 2-D DP (2), Intervals (5), Bit Manipulation (5 — finish remaining early Week 6 if needed).
* **HRT Quant:** Full timed mock: 45-min probability/brainteaser verbalization (checking $n \to 1$ and $n \to \infty$ edge cases) + 45-min Python EDA/simulation drill.
* **Amazon AI:** Full mock ML System Design (45 min) + 30-min LP Behavioral drill.
* **Portfolio Project:** Write the concise **2–3 page technical write-up** for HRT (out-of-sample decay, failure modes during regime lag) and system architecture README for Amazon.

### Week 6: Spaced Repetition, Weak-Spot Repair & Final Polish
* **Blind 75:** Re-solve all previously missed/starred problems from scratch without peeking (20–25 min cap per problem).
* **HRT Quant:** Review Xinfeng Zhou high-yield probability problems, Project Euler / CodeSignal speed drills, and narrating assumptions aloud.
* **Amazon AI:** Review all 6–8 LP stories, A/B testing formulas, Transformer/DL mechanics, and 3 end-to-end ML System Design blueprints (RAG, RecSys, Fraud Detection).
* **Final Polish:** Rest 24 hours before each interview loop; review cheat sheets only.

---

## Part 3: Possible Interview Questions & Detailed Solutions

---

### Track A: Amazon AI Engineering Questions

#### Q1 (ML/DL Mechanics): Why do we scale dot-product attention by $\frac{1}{\sqrt{d_k}}$ in Transformers, and what breaks without it?

**Answer & Detailed Math:**  
In scaled dot-product attention:
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

Suppose the entries of query vector $q \in \mathbb{R}^{d_k}$ and key vector $k \in \mathbb{R}^{d_k}$ are independent random variables with mean $0$ and variance $1$:
$$\mathbb{E}[q_i] = \mathbb{E}[k_i] = 0, \quad \text{Var}(q_i) = \text{Var}(k_i) = 1$$

For each product term $q_i k_i$:
$$\mathbb{E}[q_i k_i] = 0, \quad \text{Var}(q_i k_i) = \mathbb{E}[q_i^2 k_i^2] - 0 = \mathbb{E}[q_i^2]\mathbb{E}[k_i^2] = 1$$

Summing across all $d_k$ independent dimensions, the unscaled dot product $z = q \cdot k = \sum_{i=1}^{d_k} q_i k_i$ has:
$$\mathbb{E}[z] = 0, \quad \text{Var}(z) = \sum_{i=1}^{d_k} \text{Var}(q_i k_i) = d_k \implies \text{Std}(z) = \sqrt{d_k}$$

**Why it breaks without scaling:** When $d_k$ is large (e.g., $d_k = 64$ or $128$), the logits $z$ have large magnitude ($\sim \sqrt{d_k}$). Feeding large-magnitude logits into $\text{softmax}$ pushes the distribution toward one-hot saturation, where $\frac{\partial \text{softmax}(z)_i}{\partial z_j} \approx 0$ (**vanishing gradients**), stalling training. Dividing by $\sqrt{d_k}$ restores unit variance:
$$\text{Var}\left(\frac{q \cdot k}{\sqrt{d_k}}\right) = \frac{d_k}{(\sqrt{d_k})^2} = 1$$

**Python 3 Implementation & Gradient Saturation Verification:**
```python
import numpy as np

def softmax(x: np.ndarray, axis: int = -1) -> np.ndarray:
    x_shifted = x - np.max(x, axis=axis, keepdims=True)
    exp_x = np.exp(x_shifted)
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)

def scaled_dot_product_attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, scale: bool = True):
    d_k = Q.shape[-1]
    scores = Q @ K.swapaxes(-2, -1)
    if scale:
        scores = scores / np.sqrt(d_k)
    weights = softmax(scores, axis=-1)
    return weights @ V, weights

# Verify variance & softmax entropy collapse when d_k = 512
rng = np.random.default_rng(42)
d_k = 512
Q = rng.standard_normal((1, 8, d_k))
K = rng.standard_normal((1, 8, d_k))
V = rng.standard_normal((1, 8, d_k))

_, w_unscaled = scaled_dot_product_attention(Q, K, V, scale=False)
_, w_scaled = scaled_dot_product_attention(Q, K, V, scale=True)

print(f"Unscaled max attention weight (saturated): {w_unscaled.max(axis=-1).mean():.4f}")
print(f"Scaled   max attention weight (healthy):   {w_scaled.max(axis=-1).mean():.4f}")
```

---

#### Q2 (Stats & A/B Testing): Your team runs an A/B test for 14 days, checks the p-value every day, and stops on Day 5 when $p = 0.03$. What is wrong, and how do you fix it?

**Answer & Detailed Math:**  
This is **sequential peeking** (a form of p-hacking). A fixed-horizon t-test guarantees $\mathbb{P}(\text{Type I Error}) = \alpha = 0.05$ **only if** you look at the data **once** at the pre-committed sample size $N$:
$$N \approx \frac{2 (z_{1-\alpha/2} + z_{1-\beta})^2 \sigma^2}{\delta^2}$$
where $\delta$ is the Minimum Detectable Effect (MDE), $\sigma^2$ is metric variance, $\alpha = 0.05$ ($z_{0.975} \approx 1.96$), and power $1-\beta = 0.80$ ($z_{0.80} \approx 0.84$).

If you peek $K$ times and stop early whenever $p < 0.05$, the family-wise Type I error rate inflates dramatically above $5\%$ (often $> 20\%$ for daily peeking over 14 days).

**Fixes:**
1. Pre-compute $N$ via power analysis and **do not stop early**.
2. If early stopping is required, use **Group Sequential Testing** (e.g., O'Brien-Fleming alpha-spending boundaries) or **Always-Valid p-values / mSPRT**.

**Python 3 Simulation (Power Analysis & Peeking Inflation):**
```python
import numpy as np
from scipy import stats

def required_sample_size(mde: float, std: float, alpha: float = 0.05, power: float = 0.80) -> int:
    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)
    return int(np.ceil(2 * ((z_alpha + z_beta) * std / mde) ** 2))

def simulate_peeking_fpr(n_sims: int = 2000, n_days: int = 14, daily_n: int = 200) -> float:
    rng = np.random.default_rng(7)
    false_positives = 0
    for _ in range(n_sims):
        # Null hypothesis is TRUE: both A and B ~ N(0, 1)
        a = rng.standard_normal(n_days * daily_n)
        b = rng.standard_normal(n_days * daily_n)
        for day in range(1, n_days + 1):
            k = day * daily_n
            _, p = stats.ttest_ind(a[:k], b[:k], equal_var=True)
            if p < 0.05:
                false_positives += 1
                break
    return false_positives / n_sims

print("Required N per group (MDE=0.05, std=1.0):", required_sample_size(0.05, 1.0))
print(f"Peeking False Positive Rate (nominal 0.05): {simulate_peeking_fpr():.3f}")
```

---

#### Q3 (ML System Design): Design an end-to-end Enterprise RAG / Fraud Classification Pipeline with strict latency SLAs and severe class imbalance.

**Answer (Structured Amazon System Design Blueprint):**
1. **Requirements & SLAs:** Clarify P99 latency (e.g., `< 150ms` for online inference), throughput (QPS), and business cost of False Positives vs. False Negatives.
2. **Data & Feature Store:** Separate **offline training store** (S3/Parquet for batch feature computation + point-in-time joins to prevent data leakage) from **online feature store** (Redis/DynamoDB for `< 10ms` lookup).
3. **Handling Class Imbalance (e.g., 0.1% positive):**
   - Do **not** blindly oversample before splitting (causes leakage). Split chronologically first.
   - Use **class-weighted focal/BCE loss** during training, evaluate with **PR-AUC** (not Accuracy or ROC-AUC alone), and **calibrate probabilities** (Platt scaling / Isotonic regression) before applying a cost-optimal decision threshold.
4. **Latency vs. Throughput (RAG/LLM):**
   - **Two-stage retrieval:** Fast bi-encoder ANN search (FAISS/OpenSearch, top-100 in `< 20ms`) $\to$ cross-encoder reranker (top-5) $\to$ quantized/batched LLM generation with semantic caching.
5. **Offline vs. Online Evaluation & Drift:**
   - Offline: Precision@K, Recall@K, Faithfulness, PR-AUC.
   - Online: Shadow deployment $\to$ Canary $\to$ A/B test tracking business KPIs + **Population Stability Index (PSI)** / KL-divergence monitors for feature and prediction drift.

---

#### Q4 (Amazon Leadership Principles): "Tell me about a time you uncovered a hidden flaw in a model or system (Dive Deep / Ownership)."

**Answer (STAR Template):**
* **Situation:** Describe a production ML or simulation pipeline showing suspiciously strong offline metrics (e.g., high Sharpe or high offline AUC).
* **Task:** You needed to validate whether the performance was genuine before shipping to production.
* **Action (Dive Deep):** Walk through how you audited the feature pipeline, discovered subtle **look-ahead bias / data leakage** (e.g., using future-smoothed state $P(S_t \mid y_{1:T})$ or global normalization statistics computed across train+test), quantified the inflated metric, and re-engineered a **strictly causal** pipeline with automated leakage tests.
* **Result:** Quantify the outcome (e.g., eliminated false-positive deployment risk, established automated CI checks for future models).

---

### Track B: Hudson River Trading (HRT) Quantitative Researcher Questions

#### Q1 (Probability & Stopping Time): You flip a fair coin repeatedly. What is the expected number of flips to see two consecutive Heads (`HH`)?

**Answer & Detailed Math (First-Step Conditioning):**  
Let $E$ be the expected number of flips starting from the initial state (0 consecutive Heads).  
Let $E_H$ be the expected *additional* flips needed given we just flipped 1 Head (`H`).

Condition on the first flip from start:
* With probability $\frac{1}{2}$, we get `T` $\to$ we wasted 1 flip and return to start: $1 + E$.
* With probability $\frac{1}{2}$, we get `H` $\to$ we used 1 flip and move to state $H$: $1 + E_H$.
$$E = 1 + \frac{1}{2}E + \frac{1}{2}E_H \implies \frac{1}{2}E = 1 + \frac{1}{2}E_H \implies E = 2 + E_H$$

Now condition on the next flip from state $H$:
* With probability $\frac{1}{2}$, we get `H` $\to$ we hit `HH` and stop! (1 flip, 0 additional).
* With probability $\frac{1}{2}$, we get `T` $\to$ streak resets to start: $1 + E$.
$$E_H = 1 + \frac{1}{2}(0) + \frac{1}{2}E$$

Substitute $E_H = 1 + \frac{1}{2}E$ into $E = 2 + E_H$:
$$E = 2 + 1 + \frac{1}{2}E \implies \frac{1}{2}E = 3 \implies E = \mathbf{6}$$

*(Sanity check: By contrast, `HT` takes $E_{HT} = 4$ flips! Why? After `H`, getting `H` keeps you in state `H` instead of resetting to 0.)*

**Python 3 Monte Carlo Verification ("Derive-Then-Simulate"):**
```python
import numpy as np

def simulate_hh_flips(n_trials: int = 100_000) -> float:
    rng = np.random.default_rng(123)
    totals = np.empty(n_trials, dtype=np.int32)
    for i in range(n_trials):
        flips, streak = 0, 0
        while streak < 2:
            flips += 1
            if rng.random() < 0.5:
                streak += 1
            else:
                streak = 0
        totals[i] = flips
    return float(totals.mean())

print(f"Analytical E[HH] = 6.000 | Simulated = {simulate_hh_flips():.4f}")
```

---

#### Q2 (Linearity of Expectation): A deck of $N$ cards numbered $1 \dots N$ is shuffled uniformly. What is the expected number of fixed points (card $i$ in position $i$)? What is the variance?

**Answer & Detailed Math:**  
Let $X = \sum_{i=1}^N I_i$, where $I_i = 1$ if card $i$ is in position $i$, and $0$ otherwise.  
By **Linearity of Expectation** (holds *even though $I_i$ are dependent!*):
$$\mathbb{E}[I_i] = \mathbb{P}(\text{card } i \text{ at pos } i) = \frac{1}{N} \implies \mathbb{E}[X] = \sum_{i=1}^N \frac{1}{N} = \mathbf{1}$$

For **Variance**, $\text{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$:
$$\mathbb{E}[X^2] = \sum_{i=1}^N \mathbb{E}[I_i^2] + \sum_{i \neq j} \mathbb{E}[I_i I_j]$$
* There are $N$ diagonal terms with $\mathbb{E}[I_i^2] = \frac{1}{N}$, summing to $1$.
* There are $N(N-1)$ off-diagonal terms with $\mathbb{E}[I_i I_j] = \mathbb{P}(I_i=1, I_j=1) = \frac{1}{N(N-1)}$, summing to $1$.
$$\mathbb{E}[X^2] = 1 + 1 = 2 \implies \text{Var}(X) = 2 - 1^2 = \mathbf{1} \quad (\text{for all } N \ge 2)$$

**Python 3 Monte Carlo Verification:**
```python
import numpy as np

def verify_fixed_points(n_cards: int = 52, n_trials: int = 50_000):
    rng = np.random.default_rng(99)
    target = np.arange(n_cards)
    matches = [np.sum(rng.permutation(n_cards) == target) for _ in range(n_trials)]
    arr = np.array(matches)
    print(f"E[X]: {arr.mean():.4f} (theory: 1.0) | Var(X): {arr.var():.4f} (theory: 1.0)")

verify_fixed_points()
```

---

#### Q3 (Time-Series & Anti-Overfitting): Why is a smoothed HMM state $P(S_t \mid y_{1:T})$ invalid in backtesting, and how do you compute a strictly causal filter $P(S_t \mid y_{1:t})$?

**Answer & Detailed Math:**  
* **Smoothed probability** $P(S_t \mid y_{1:T})$ conditions on the entire dataset up to final time $T > t$. Using it to trade at time $t$ leaks future volatility and regime transitions (**look-ahead bias**).
* **Filtered probability** $P(S_t \mid y_{1:t})$ uses only observations available at or before time $t$ via the two-step **Bayes' recursion**:
  1. **Predict:** $P(S_t = j \mid y_{1:t-1}) = \sum_i A_{ij} P(S_{t-1} = i \mid y_{1:t-1})$
  2. **Update:** $P(S_t = j \mid y_{1:t}) \propto P(y_t \mid S_t = j) \cdot P(S_t = j \mid y_{1:t-1})$

Additionally, when testing $M$ strategy variants, the **Deflated Sharpe Ratio (DSR)** adjusts the observed Sharpe $\widehat{SR}$ for multiple testing (inflating the benchmark hurdle $\widehat{SR}_0 \propto \sqrt{2 \ln M}$) and non-normality (skewness $\gamma_3$, kurtosis $\gamma_4$).

**Python 3 Causal 2-State Regime Filter:**
```python
import numpy as np
from scipy.stats import norm

def causal_hmm_filter(returns: np.ndarray, A: np.ndarray, mu: np.ndarray, sigma: np.ndarray) -> np.ndarray:
    """Strictly causal forward filter: outputs P(S_t | y_{1:t}) at each step t."""
    T, K = len(returns), len(mu)
    filtered = np.zeros((T, K))
    # Stationary / uniform prior
    prior = np.ones(K) / K

    for t in range(T):
        if t > 0:
            prior = filtered[t - 1] @ A  # Predict step: P(S_t | y_{1:t-1})
        likelihood = norm.pdf(returns[t], loc=mu, scale=sigma)
        unnorm = prior * likelihood      # Update step: P(y_t | S_t) * P(S_t | y_{1:t-1})
        filtered[t] = unnorm / unnorm.sum()
    return filtered

# Example: Low-vol vs High-vol regime
A = np.array([[0.95, 0.05], [0.10, 0.90]])
mu = np.array([0.0005, -0.001])
sigma = np.array([0.01, 0.03])
sample_returns = np.array([0.002, -0.001, 0.045, -0.052, 0.031])
print("Filtered P(High-Vol | y_{1:t}):", np.round(causal_hmm_filter(sample_returns, A, mu, sigma)[:, 1], 4))
```

---

#### Q4 (Market Microstructure & Systems Coding): Define Order Book Imbalance (OBI), explain why VWAP is not an alpha signal, and implement an $O(1)$ Ring Buffer for streaming tick metrics.

**Answer & Math:**  
* **Order Book Imbalance (OBI)** at best bid/ask measures short-horizon buying vs. selling pressure:
  $$\text{OBI}_t = \frac{V_t^{\text{bid}} - V_t^{\text{ask}}}{V_t^{\text{bid}} + V_t^{\text{ask}}} \in [-1, +1]$$
  High positive $\text{OBI}_t$ predicts short-term upward mid-price pressure (before alpha decays over milliseconds to seconds).
* **Alpha vs. Execution:** **VWAP** (Volume-Weighted Average Price) is an **execution algorithm** that slices a parent order across time to track market volume and minimize market impact—it does not predict price direction. Mixing VWAP into an alpha selector confuses *what to trade* with *how to fill*.

**Python 3 Fixed-Capacity Ring Buffer ($O(1)$ Rolling Tick Mean/Variance):**
```python
class TickRingBuffer:
    """O(1) memory & O(1) update ring buffer for streaming L1/L2 tick metrics."""
    def __init__(self, capacity: int):
        self.cap = capacity
        self.buf = [0.0] * capacity
        self.idx = 0
        self.count = 0
        self.running_sum = 0.0

    def push(self, val: float) -> float:
        if self.count == self.cap:
            self.running_sum -= self.buf[self.idx]
        else:
            self.count += 1
        self.buf[self.idx] = val
        self.running_sum += val
        self.idx = (self.idx + 1) % self.cap
        return self.running_sum / self.count

rb = TickRingBuffer(capacity=3)
for obi in [0.20, 0.50, -0.10, 0.80]:
    print(f"Pushed OBI={obi:+.2f} -> Rolling Mean={rb.push(obi):+.4f}")
```
