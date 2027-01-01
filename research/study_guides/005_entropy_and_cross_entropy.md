# 005 — Entropy, Cross-Entropy & Measuring Surprise

## The Big Idea
How do you measure "surprise" mathematically? If a team lines up on 3rd & 14 and passes, nobody blinks. If they line up in heavy goal-line formation on 2nd & 1 and throw a 40-yard bomb, the defense is stunned.

**Entropy** measures *how unpredictable a situation is on average*. **Cross-Entropy (Log-Loss)** measures *how surprised a specific predictor was by what actually happened*—making it the perfect mathematical ruler for offensive disguise!

---

## The Intuition

### 1. Entropy = Average Uncertainty
Imagine playing "20 Questions" to guess whether the next play is a Run or a Pass:
- **Team A runs 100% of the time ($p = 0$):** You already know the answer before asking a single question. **Entropy = 0** (zero uncertainty).
- **Team B passes 50% and runs 50% ($p = 0.5$):** It's a pure coin flip. You have **maximum uncertainty** (**Entropy = 1 bit**).
- **Team C passes 95% of the time ($p = 0.95$):** Almost completely predictable again—very **low entropy**.

![Entropy Curve](images/005_entropy_coin_flip.png)

### 2. Cross-Entropy = How Shocked Was Our Model?
Now suppose our pre-snap model looks at the formation and situation and predicts a pass probability $\hat{p}$:
- Suppose a **Pass actually happens** ($y = 1$):
  - If the model predicted **90% Pass**, it wasn't surprised at all → **tiny Cross-Entropy (0.11)**.
  - If the model predicted **50% Pass**, it was mildly surprised → **medium Cross-Entropy (0.69)**.
  - If the model predicted **8% Pass**, the offense totally fooled the model → **HUGE Cross-Entropy (2.53)!**

Notice how the curve shoots up sharply when a rare event happens. Being *confidently wrong* gets punished much harder than being unsure!

![Cross-Entropy Surprise Curve](images/005_cross_entropy_surprise.png)

### Two Jobs for One Formula
Cross-entropy pulls double duty in our project:
1. **Training loss:** When we train our Logistic Regression or GBM, we want the *lowest* average cross-entropy (least surprised = best predictor).
2. **Disguise / Predictability metric:** Once our league-average model is frozen, we measure each *team's* average cross-entropy on unseen games:
   - **Low average surprise** = predictable offense (easy for defenses to key on!).
   - **High average surprise** = unpredictable, disguised offense!

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
This is the heart of **Step 3 (Scoring the Surprise)**:
- Every single play gets a `Surprise` score using binary cross-entropy.
- Averaging `Surprise` across a team's plays directly answers **Coaching Question #1**: *"Which opponents are the most predictable vs. most surprising?"*

---

## Under the Hood: Light Math
You only need **logarithms** from Algebra II! Remember that for any probability $\hat{p}$ between $0$ and $1$, $\ln(\hat{p})$ is *negative* (and $\ln(1) = 0$), so putting a minus sign in front makes $-\ln(\hat{p})$ **always positive**:

- If a **Pass** happens ($y_i = 1$): $\text{Surprise}_i = -\ln(\hat{p}_i)$
- If a **Run** happens ($y_i = 0$): $\text{Surprise}_i = -\ln(1 - \hat{p}_i)$

We combine both cases into one slick formula (binary cross-entropy):
$$\text{Surprise}_i = -\Big[\, y_i \ln(\hat{p}_i) + (1 - y_i)\ln(1 - \hat{p}_i) \,\Big]$$

Look how the $y_i$ and $(1 - y_i)$ act like **on/off light switches**:
- When $y_i = 1$ (Pass), the second term multiplies by $(1 - 1) = 0$ and disappears, leaving $-\ln(\hat{p}_i)$.
- When $y_i = 0$ (Run), the first term multiplies by $0$ and disappears, leaving $-\ln(1 - \hat{p}_i)$.

*(Check it: if $\hat{p} = 0.50$, $-\ln(0.50) \approx 0.693$. If $\hat{p} = 0.01$, $-\ln(0.01) \approx 4.605$!)*

---

## Quick Check-Yourself
## Practice Problems

1. **Suppose our model predicts $\hat{p} = 0.90$ (90% Pass), and the offense actually *runs* ($y = 0$). Which number goes inside the log: `0.90` or `0.10`?**
   <details><summary>Click for answer</summary>
   **`0.10`**! Because the offense ran, we evaluate $-\ln(1 - 0.90) = -\ln(0.10) \approx 2.30$—a big surprise!
1. **Score Two Plays' Surprise:** Using the natural log values $\ln(0.90) \approx -0.105$, $\ln(0.50) \approx -0.693$, and $\ln(0.10) \approx -2.303$, compute the Cross-Entropy Surprise score for:
   - **Play A:** Model predicts `90% Pass` ($\hat{p} = 0.90$), and the offense **Passes** ($y = 1$).
   - **Play B:** Model predicts `90% Pass` ($\hat{p} = 0.90$), and the offense **Runs** ($y = 0$).
   <details><summary>Click for step-by-step solution</summary>

   - **Play A ($y = 1$):** $\text{Surprise} = -\ln(0.90) \approx \mathbf{0.105}$ (barely surprised at all!).
   - **Play B ($y = 0$):** $\text{Surprise} = -\ln(1 - 0.90) = -\ln(0.10) \approx \mathbf{2.303}$ (over **20 times** more surprising!).
   </details>

2. **Why is it dangerous if a model is *overconfident* (predicting 99.9% pass when the true rate is 90%)?**
   <details><summary>Click for answer</summary>
   Because $-\ln(0.001) \approx 6.9$! Just a few rare runs will explode the team's average surprise score. That's why we check **calibration** first.
2. **Rank Three Teams by Entropy:** Without a calculator, rank these three teams from **lowest entropy (most predictable)** to **highest entropy (most unpredictable)**:
   - Team X: Passes 50% of the time
   - Team Y: Passes 95% of the time
   - Team Z: Passes 20% of the time
   <details><summary>Click for step-by-step solution</summary>

   **Lowest → Highest Entropy:** **Team Y** (95/5 — almost always passes) → **Team Z** (20/80 — leans heavily run) → **Team X** (50/50 — pure coin flip, maximum entropy = 1 bit!).
   </details>

3. **Average Team Surprise:** Over 3 plays against our frozen league-average model, an offense had Surprise scores of `0.11`, `0.22`, and `2.53`.
   - (a) What is the team's average Surprise (mean log-loss)?
   - (b) Notice how one huge disguised play (`2.53`) pulled the average way up—what does that tell you about checking *calibration* before ranking teams?
   <details><summary>Click for step-by-step solution</summary>

   - (a) Average $= \frac{0.11 + 0.22 + 2.53}{3} = \frac{2.86}{3} \approx \mathbf{0.953}$.
   - (b) Because $-\ln(\hat{p})$ spikes sharply near 0, if a model is poorly calibrated and overconfidently predicts `0.001` instead of `0.08`, a single play could get a score of `6.9` and unfairly distort a team's ranking!
   </details>

---

## Quick Quiz

1. **For a binary Run/Pass choice, at what true pass probability $p$ is *Entropy* (uncertainty) at its maximum?**
   - A) $p = 0.0$
   - B) $p = 0.25$
   - C) $p = 0.50$
   - D) $p = 1.0$

2. **If a Pass occurs ($y = 1$), which predicted pass probability $\hat{p}$ produces the *highest* Cross-Entropy Surprise score?**
   - A) $\hat{p} = 0.95$
   - B) $\hat{p} = 0.50$
   - C) $\hat{p} = 0.20$
   - D) $\hat{p} = 0.05$

3. **True or False:** A team with a *lower* average Cross-Entropy against our league-average model is *more predictable* to defenses.

4. **Why is there a minus sign in front of $\ln(\hat{p})$ in the Surprise formula $-\ln(\hat{p})$?**
   - A) Because for any probability between 0 and 1, $\ln(\hat{p})$ is negative, so the minus sign turns Surprise into a positive number
   - B) Because Surprise is always negative
   - C) To cancel out $y_i$
   - D) Because logarithms are always greater than 1

<details><summary>Click for Quiz Answer Key</summary>

1. **C** — A 50/50 coin flip has maximum uncertainty (1.0 bit).
2. **D** — Predicting only 5% Pass when a Pass happens produces the biggest shock ($-\ln(0.05) \approx 3.00$).
3. **True** — Lower log-loss means the model easily guessed their play calls!
4. **A** — $\ln(\hat{p}) \le 0$ for $\hat{p} \in (0, 1]$, so $-\ln(\hat{p}) \ge 0$.
</details>
