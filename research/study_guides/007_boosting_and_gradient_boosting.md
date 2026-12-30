# 007 — Boosting & Gradient Boosting (Learning from Mistakes)

## The Big Idea
A single shallow decision tree is too simple (it misses subtle football patterns). A single deep decision tree overfits (it memorizes noise).

**Boosting** solves both problems at once using teamwork: instead of building one giant know-it-all tree, you build **a sequence of dozens or hundreds of tiny, simple trees—where each new tree focuses strictly on fixing the mistakes left behind by all the trees before it!**

---

## The Intuition: A Coaching Staff Reviewing Film in Rounds

Imagine an offensive analyst trying to predict Pass Probability, working with a team of assistants one at a time:

1. **Start (Tree 0):** Make the simplest possible guess—just predict the league average (**56% Pass**) for every play.
2. **Check the Mistakes (Residuals):** Where was that flat guess *most wrong*?
   - On 3rd & 10, teams actually pass ~85% of the time (mistake: **+29% too low**).
   - On 1st & Goal at the 1, teams pass ~25% of the time (mistake: **-31% too high**).
3. **Call in Assistant #1 (Tree 1):** Tell Tree 1: *"Don't predict the whole game—just build a tiny tree to predict **those leftover mistakes**!"* Add a small fraction (say, 10% = the **learning rate**) of Tree 1's fix to our prediction.
4. **Recalculate the Leftover Mistakes:** Our big mistakes just shrank! Now maybe we're still wrong when a team lines up in `21 Personnel` or `Empty Shotgun`.
5. **Call in Assistant #2 (Tree 2):** Build another tiny tree to fix *those* remaining mistakes, add a small fraction of it, and repeat 100 times!

```mermaid
flowchart LR
    B["Start: Baseline Guess\n(e.g., Logistic Model)"] --> R1["Compute Leftover\nMistakes (Residuals)"]
    R1 --> T1["Tiny Tree 1\nFits Mistakes"]
    T1 --> U1["Update Prediction\n+ learning_rate × Tree 1"]
    U1 --> R2["Compute New\nSmaller Mistakes"]
    R2 --> T2["Tiny Tree 2\nFits New Mistakes"]
    T2 --> U2["Final Combined\nPrediction!"]
```

Watch how stacking just 3 tiny step-function trees turns a flat average into a smooth curve that hugs the real football pattern:

![Gradient Boosting Stages](images/007_gradient_boosting_stages.png)

### Why Is It Called *Gradient* Boosting?
Remember Guide `002` (Losses and Gradients)!
- When minimizing **Squared Error** (like predicting EPA), the downhill gradient direction is literally the **residual** (`Actual - Predicted`).
- When minimizing **Cross-Entropy** (like predicting Pass vs. Run), the downhill gradient works the exact same way in **log-odds space**: each new tiny tree nudges the log-odds score downhill to shrink the cross-entropy loss!

That's why Gradient Boosting (libraries like **XGBoost**, **LightGBM**, and **CatBoost**) is the #1 workhorse model for tabular sports data.

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
In **Step 2 (Enhancement: Residual Gradient-Boosted Model)**, we start from our **Situational Logistic Regression's** log-odds score (`init_score` / `base_margin`) instead of a flat average, and let Gradient Boosting build tiny trees on top of it!
- First using the *same* situational features → measures how much **non-linearity** helps.
- Next adding **personnel and formation** → cleanly isolates how much extra predictive power alignment gives us!

---

## Under the Hood: Light Math
Think of Gradient Boosting as a running sum of tiny corrections:

$$\text{Prediction}_0(x) = \text{Baseline}(x)$$
$$\text{Prediction}_1(x) = \text{Prediction}_0(x) + \eta \cdot \text{Tree}_1(x)$$
$$\text{Prediction}_2(x) = \text{Prediction}_1(x) + \eta \cdot \text{Tree}_2(x)$$
$$\vdots$$
$$\text{Final}(x) = \text{Baseline}(x) + \eta \cdot \text{Tree}_1(x) + \eta \cdot \text{Tree}_2(x) + \dots + \eta \cdot \text{Tree}_M(x)$$

Where:
- $M$ = number of trees (e.g., 100 to 500 tiny trees)
- $\eta$ (Greek letter *eta*) = **learning rate** (e.g., $0.05$ or $0.10$)—shrinking each tree's vote so no single tree overreacts to noise!
- For Pass/Run classification, $\text{Final}(x)$ is a **log-odds score** $z$, which gets passed through the sigmoid $\hat{p} = \frac{1}{1 + e^{-z}}$ at the very end to produce a valid 0%–100% probability.

---

## Practice Problems

1. **Boost Two Rounds by Hand:** Suppose we want to predict EPA for a play whose actual EPA is `+1.20`.
   - Start with Baseline (Tree 0): $\text{Pred}_0 = +0.10$.
   - Tree 1 predicts the residual as `+1.00`. Using learning rate $\eta = 0.20$, compute $\text{Pred}_1$ and the *new* leftover residual!
   - Tree 2 predicts the new residual as `+0.80`. With $\eta = 0.20$, compute $\text{Pred}_2$.
   <details><summary>Click for step-by-step solution</summary>

   - **Initial residual:** $1.20 - 0.10 = +1.10$.
   - **After Tree 1:** $\text{Pred}_1 = 0.10 + (0.20)(1.00) = \mathbf{+0.30}$.
   - **New residual:** $1.20 - 0.30 = \mathbf{+0.90}$ (already smaller!).
   - **After Tree 2:** $\text{Pred}_2 = 0.30 + (0.20)(0.80) = 0.30 + 0.16 = \mathbf{+0.46}$.
   
   Notice how each tiny tree steadily closes the gap without jumping too wildly!
   </details>

2. **From Baseline Log-Odds to Boosted Probability:** In Step 2 of `01_DISGUISE_VALUE.md`, our situational Logistic Regression outputs a baseline log-odds score of $z_0 = +0.50$ for a play on `2nd & 6`. Then our Gradient Boosted trees see `22 Personnel` (heavy run look) and add a combined adjustment of `-1.50` to the log-odds.
   - (a) What is the final log-odds score $z_{\text{final}}$?
   - (b) Using $e^1 \approx 2.72$, what is the final predicted pass probability $\hat{p} = \frac{1}{1 + e^{-z_{\text{final}}}}$?
   <details><summary>Click for step-by-step solution</summary>

   - (a) $z_{\text{final}} = 0.50 + (-1.50) = \mathbf{-1.00}$.
   - (b) $\hat{p} = \frac{1}{1 + e^{-(-1.00)}} = \frac{1}{1 + 2.72} = \frac{1}{3.72} \approx \mathbf{0.27}$ (**27% Pass**).
   
   That's how `init_score` residual boosting works—situation said "slight pass lean," and personnel pulled it down to 27%!
   </details>

---

## Quick Quiz

1. **In Gradient Boosting, how are the trees trained?**
   - A) All trees are trained independently at the exact same time on random guesses
   - B) Sequentially—each new tree is trained to fix the leftover mistakes (residuals/gradients) of all previous trees
   - C) Only one giant tree is trained
   - D) Trees are trained backwards from the test set

2. **Why do Gradient Boosted models usually use *shallow* trees (depth 2–5) and a *small* learning rate (like `0.05`)?**
   - A) So each tree makes a small, safe correction instead of overfitting to noisy plays
   - B) Because Python doesn't allow deep trees
   - C) Because shallow trees always have zero error on their own
   - D) To make the probabilities negative

3. **True or False:** If you keep adding 10,000 trees to a Gradient Boosted model without checking your out-of-sample Validation set, it can eventually start overfitting.

4. **When we pass our Situational Logistic Regression's log-odds as `init_score` into Gradient Boosting, what are the boosted trees learning?**
   - A) Everything from scratch, ignoring the logistic regression
   - B) Only the extra non-linear patterns and personnel/formation adjustments *on top of* the situational baseline
   - C) Only the team names
   - D) Only the final score of the game

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Sequential mistake-fixing is the core idea of boosting.
2. **A** — Small steps from simple trees build a smooth, generalizable model.
3. **True** — Too many boosting rounds will eventually memorize training noise, which is why we monitor Validation log-loss!
4. **B** — Starting from `init_score` isolates the exact improvement added by non-linearities and alignment features.
</details>
