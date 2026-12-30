# 001 — Train-Test Splits & Avoiding Future Lookahead

## The Big Idea
Imagine studying for a math test by memorizing the exact answer key (`1: B, 2: D, 3: A...`). You'd get a 100% on *that* sheet—and completely bomb a new test with different questions.

Machine learning models have the exact same problem. To know whether a football model actually understands football—or just memorized past plays—we **hide part of our data in a locked vault** before training, and only open it at the very end to grade the model.

---

## The Intuition: Film Study vs. Game Day

Think of building a model like preparing a quarterback for Sunday:
- **Training Data ("Film Study"):** Plays the model is allowed to study and learn patterns from.
- **Test / Validation Data ("Game Day"):** Brand-new plays the model has **never seen before**. This is the only honest way to measure how good it really is.

### Why Football Needs a *Temporal* (Time-Based) Split
In many school examples, people split data randomly—shuffling all plays like a deck of cards and putting 80% in Training and 20% in Testing.

**In football, random splitting is cheating!** Here's why:
- Offenses evolve every year (new coaches, new rules, new formations).
- If your model trains on Week 10 of 2024 and gets tested on Week 9 of 2024, it already "knows" how teams played in 2024! That's called **future lookahead** (or **data leakage**).
- In real life, a coach only has *past* seasons to predict *future* games.

So we draw a strict line in time: **train on earlier seasons (e.g., 2019–2024), test on later seasons (2025–2026).**

![Temporal vs Random Split](images/001_temporal_vs_random_split.png)

### Spotting Overfitting
If you make a model too complicated, its mistakes on the **Training** data keep shrinking toward zero—because it starts memorizing weird one-off plays (like a random windy game in Buffalo). Meanwhile, its mistakes on the unseen **Test** data start getting *worse*. That U-turn is called **overfitting**.

![Overfitting Curve](images/001_overfitting_curve.png)

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
In Step 1 of our Disguise Value project, we split `nflverse` data strictly by season (2019–2024 for training, 2025–2026 for out-of-sample validation). That way, when we score how "surprising" a team's plays were in 2025–2026, our model is making genuinely blind pre-snap predictions—just like a defensive coordinator on the sideline.

---

## Under the Hood: Light Math
There is no fancy math here—just disciplined accounting! Suppose you have $N$ total plays:
- Split them by time cutoff $T_{\text{cutoff}}$:
  $$\text{Train} = \{ \text{plays with season} \le T_{\text{cutoff}} \}, \qquad \text{Test} = \{ \text{plays with season} > T_{\text{cutoff}} \}$$
- **Golden Rule:** Any average, scaling factor, or model weight must be calculated **only on Train**, then applied unchanged to **Test**. If you compute an average across all 8 seasons first and *then* split, future information has already leaked into your training set!

---

## Practice Problems

1. **Spot the Leakage:** You want to predict whether an offense will pass on Week 5 of the 2025 season. Which of the following features are **allowed** (no leakage) and which are **cheating** (leakage)?
   - (a) The offense's pass rate during Weeks 1–4 of 2025
   - (b) The offense's full-season 2025 pass rate
   - (c) Whether the QB ends up getting sacked on that play
   - (d) The score differential right before the snap
   <details><summary>Click for step-by-step solution</summary>

   - **(a) Allowed:** Weeks 1–4 already happened before Week 5.
   - **(b) Cheating (Leakage):** Full-season 2025 includes Weeks 5–18, which haven't happened yet!
   - **(c) Cheating (Leakage):** A sack only happens *after* the snap—and only on pass plays! Including it would let the model cheat.
   - **(d) Allowed:** The scoreboard is visible to everyone before the snap.
   </details>

2. **Scaling Without Cheating:** Suppose you want to normalize `yards_to_go` by subtracting the average `yards_to_go`. In your Training set (2019–2024), the average is `8.6` yards. In your Test set (2025–2026), the average is `8.2` yards. Which average should you subtract from the Test set plays, and why?
   <details><summary>Click for step-by-step solution</summary>

   Subtract **`8.6` (the Training average)** from *both* Training and Test! On game day, you don't know the future season's average yet—every transformation learned during training must be frozen and applied unchanged to Test.
   </details>

3. **Diagnosing Model Behavior:** Look at these three models' error rates (lower is better):
   - Model A: Train Error = `0.62`, Test Error = `0.63`
   - Model B: Train Error = `0.48`, Test Error = `0.50`
   - Model C: Train Error = `0.15`, Test Error = `0.71`
   
   Label each model as **Underfitting**, **Just Right**, or **Overfitting**.
   <details><summary>Click for step-by-step solution</summary>

   - **Model A:** Underfitting (bad on both Train and Test—too simple).
   - **Model B:** Just Right (lowest Test error and small gap between Train and Test).
   - **Model C:** Overfitting (tiny Train error from memorizing past plays, terrible Test error on unseen games).
   </details>

---

## Quick Quiz

1. **Why do we use a *temporal* split instead of a random split in NFL analytics?**
   - A) Random splits take too long for Python to run
   - B) Offenses and rules evolve over time, so random splits leak future season patterns into training
   - C) Temporal splits always give higher accuracy on the test set
   - D) Random splits delete too many plays

2. **True or False:** If your Training Error drops from `0.40` to `0.10`, your model is guaranteed to be better on next season's games.

3. **Which of the following is an example of *future lookahead*?**
   - A) Using down and distance before the snap
   - B) Using a team's 2019–2023 pass rate to predict a 2024 play
   - C) Training on Weeks 1–18 of 2024 to predict Week 6 of 2024
   - D) Using the weather forecast 1 hour before kickoff

4. **When you compare two candidate models (say, Logistic Regression vs. Gradient Boosting), which score should decide the winner?**
   - A) Training set score
   - B) Out-of-sample Validation / Test set score
   - C) Whichever model has more features
   - D) Whichever model took longer to train

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Random splits mix future weeks/seasons into training, giving an unrealistically optimistic score.
2. **False** — A huge drop in Training Error often means **overfitting**, which can make future Test Error *worse*.
3. **C** — Training on later weeks of 2024 to predict Week 6 peeks into the future.
4. **B** — Only performance on unseen out-of-sample data tells you how well the model generalizes.
</details>
