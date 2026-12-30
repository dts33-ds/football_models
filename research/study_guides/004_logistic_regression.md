# 004 — Logistic Regression (Turning Scores into Probabilities)

## The Big Idea
In our Disguise Value project, we aren't predicting yards or points first—we're predicting a **Yes/No outcome**: *Will the offense **Pass (1)** or **Run (0)**?*

A straight line fails at predicting probabilities because a straight line keeps going forever—eventually predicting **130% chance of a pass** or **-20% chance of a pass**, which makes no sense! **Logistic Regression** solves this by taking a normal linear score and passing it through an S-shaped "squasher" called the **sigmoid function**, squeezing every prediction neatly between **0% and 100%**.

---

## The Intuition: The Two-Step Machine

Think of Logistic Regression as a two-stage machine:

1. **Stage 1 — Compute a "Pass Tendency Score" ($z$):**
   Just like Linear Regression, add up weighted football clues:
   - Long yards to go? **Add points** to $z$.
   - Trailing late in the 4th quarter? **Add points** to $z$.
   - Heavy 22 personnel on the goal line? **Subtract points** from $z$.
   
   This raw score $z$ can be *any* number—from $-10$ (screaming "RUN!") to $0$ (total toss-up) to $+10$ (screaming "PASS!").

2. **Stage 2 — Squash $z$ into a 0%–100% Probability:**
   Feed $z$ through the **Logistic (Sigmoid) S-curve**:
   - $z = 0 \longrightarrow \mathbf{50\%}$ pass
   - Large positive $z$ (like $+3$) $\longrightarrow$ approaches **100%** (e.g., 95%), never crosses it
   - Large negative $z$ (like $-3$) $\longrightarrow$ approaches **0%** (e.g., 5%), never goes negative

![Linear vs Logistic Regression](images/004_linear_vs_logistic.png)

Look at how concrete football situations map cleanly along the S-curve:

![Sigmoid Score to Probability](images/004_score_to_probability.png)

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
In **Step 2 (Baseline: Situational-Only Linear Model)**, we train a Logistic Regression using *only* game-situation features (down, distance, score differential, time remaining, home/away).
- Its output is $\hat{p}_{\text{sit}}$: *"Just knowing the scoreboard and down-and-distance, how likely is a pass?"*
- Then in our enhanced model, we take this baseline's raw score $z$ (**log-odds**) and let a Gradient Boosted model add adjustments on top of it for non-linear patterns and personnel/formation!

---

## Under the Hood: Light Math
All you need here is the Algebra II number $e \approx 2.718$ and exponents!

1. **Step 1 (Linear Score):**
   $$z = w_0 + w_1 x_1 + w_2 x_2 + \dots + w_k x_k$$

2. **Step 2 (Sigmoid / Logistic Transfer Function):**
   $$\hat{p} = \frac{1}{1 + e^{-z}}$$

Plug in three easy numbers to see why it *always* stays between $0$ and $1$:
- **When $z = 0$:** $e^0 = 1$, so $\hat{p} = \frac{1}{1 + 1} = \mathbf{0.50}$ (50%).
- **When $z = +3$:** $e^{-3} \approx 0.05$, so $\hat{p} = \frac{1}{1 + 0.05} \approx \mathbf{0.95}$ (95%).
- **When $z = -3$:** $e^{+3} \approx 20.1$, so $\hat{p} = \frac{1}{1 + 20.1} \approx \mathbf{0.05}$ (5%).

Because $e^{-z}$ is *always positive*, the denominator $1 + e^{-z}$ is *always greater than 1*, so $\hat{p}$ is **mathematically trapped between 0 and 1 forever!**

*(Bonus vocabulary: If you solve $\hat{p} = \frac{1}{1 + e^{-z}}$ backwards for $z$, you get $z = \ln\!\left(\frac{\hat{p}}{1 - \hat{p}}\right)$, which is called the **log-odds** or **logit**. That's why we pass the baseline's log-odds $z$ directly into our boosted model in Step 2!)*

---

## Practice Problems

1. **Run the Sigmoid Machine:** Using $\hat{p} = \frac{1}{1 + e^{-z}}$ (hint: $e^1 \approx 2.72$, $e^2 \approx 7.39$, $e^{-1} \approx 0.37$, $e^{-2} \approx 0.14$), calculate the predicted pass probability for:
   - (a) $z = 0$
   - (b) $z = +2$
   - (c) $z = -1$
   <details><summary>Click for step-by-step solution</summary>

   - (a) $z = 0$: $\hat{p} = \frac{1}{1 + e^0} = \frac{1}{1 + 1} = \mathbf{0.50}$ (50%).
   - (b) $z = +2$: $\hat{p} = \frac{1}{1 + 0.14} = \frac{1}{1.14} \approx \mathbf{0.88}$ (88%).
   - (c) $z = -1$: $\hat{p} = \frac{1}{1 + 2.72} = \frac{1}{3.72} \approx \mathbf{0.27}$ (27%).
   </details>

2. **Symmetry Check:** Notice in Problem 1 that when $z = +2$, $\hat{p} \approx 0.88$. Without using a calculator, what must $\hat{p}$ be when $z = -2$?
   <details><summary>Click for step-by-step solution</summary>

   **`0.12` (12%)!** The sigmoid S-curve is perfectly symmetric around $z = 0$: flipping the sign of $z$ flips $\hat{p}$ to $1 - \hat{p}$ ($1 - 0.88 = 0.12$).
   </details>

3. **From Football Features to Pass Probability:** Suppose a logistic regression has linear score:
   $$z = -1.2 + 0.25(\text{yards\_to\_go}) - 0.10(\text{score\_diff})$$
   Find $z$ and state whether the model predicts **more than 50% Pass** or **less than 50% Pass** on `3rd & 8` when your team is *winning* by 10 points (`score_diff = +10`).
   <details><summary>Click for step-by-step solution</summary>

   $$z = -1.2 + 0.25(8) - 0.10(10) = -1.2 + 2.0 - 1.0 = \mathbf{-0.2}$$
   Because $z < 0$, the predicted pass probability is **less than 50%** (specifically $\frac{1}{1 + e^{0.2}} \approx 45\%$). Even though it's 3rd & 8, being up by 10 nudges the model slightly toward running!
   </details>

---

## Quick Quiz

1. **Why can't we just use plain Linear Regression to predict the probability of a Pass (`0` or `1`)?**
   - A) Linear regression only works with positive features
   - B) A straight line can output impossible probabilities below 0% or above 100%
   - C) Linear regression takes too long to compute
   - D) Probabilities must always be whole numbers

2. **In Logistic Regression, if the raw linear score $z$ is a *large negative* number (like $z = -5$), the predicted probability $\hat{p}$ is:**
   - A) Negative
   - B) Close to `0.50`
   - C) Very close to `0` (but still positive)
   - D) Very close to `1`

3. **True or False:** When $z = 0$, the sigmoid function always outputs $\hat{p} = 0.50$ (50%).

4. **What is the raw linear score $z = \ln\!\left(\frac{\hat{p}}{1 - \hat{p}}\right)$ called?**
   - A) Residual
   - B) Log-odds (or logit)
   - C) Entropy
   - D) Expected Points

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Straight lines extend to $-\infty$ and $+\infty$, violating the 0–1 bounds of probability.
2. **C** — As $z \to -\infty$, $e^{-z}$ becomes huge, so $\frac{1}{1 + e^{-z}}$ gets very close to 0 without ever reaching it.
3. **True** — $e^0 = 1$, so $\frac{1}{1 + 1} = 0.50$.
4. **B** — Log-odds (logit), which is also the `init_score` we pass into Gradient Boosting in Step 2!
</details>
