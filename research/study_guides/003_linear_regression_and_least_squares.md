# 003 — Linear Regression & Least Squares

## The Big Idea
Linear regression is the simplest, most trusted tool in data science: **given a scatter plot of noisy data, draw the single straight line that fits it best.** "Least Squares" is simply the rule we use to decide which line wins.

---

## The Intuition: Predicting Expected Points from Field Position

Suppose you plot every 1st-and-10 play in the NFL by **where the ball is on the field** (from your own 10-yard line to the opponent's 10-yard line) and the **average points scored on that drive**.

The dots won't line up perfectly—football is messy!—but you'll see a clear upward trend: the closer you are to the opponent's end zone, the more points you expect to score.

Now draw a straight line through the dots. For every dot:
- The vertical gap between the **actual dot** and **your line's prediction** is called a **residual** (the leftover mistake).
- Some dots sit *above* the line (positive residual), and some sit *below* the line (negative residual).

![Least Squares Residuals](images/003_least_squares_residuals.png)

### Why Do We *Square* the Residuals?
Why not just add up all the residuals? Two big reasons:
1. **Positives and negatives would cancel out!** A terrible line that misses by $+5$ on one play and $-5$ on another would look like $0$ total error. Squaring makes every mistake positive: $(-5)^2 = +25$.
2. **Big mistakes hurt way more than small mistakes.** Missing by $4$ yards ($4^2 = 16$) counts 16 times as much as missing by $1$ yard ($1^2 = 1$). So the line tries really hard not to be wildly wrong on any point.

**Least Squares** literally means: *pick the line whose **sum of squared residuals** is as small ("least") as possible.*

![Bad Line vs Least Squares Best Line](images/003_bad_vs_good_line.png)

### Adding More Clues (Multiple Linear Regression)
In real football, field position isn't the only clue—you also know **down**, **yards to go**, **score differential**, and **time remaining**. Linear regression handles multiple clues just as easily: it gives each clue its own weight (like a recipe: *"add a little for field position, subtract a little for yards to go..."*) and finds the weights that minimize the total squared error.

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
1. Linear models are the direct foundation for our **Step 2 Baseline Logistic Regression** (which starts with a linear recipe of situational clues before squashing it into a probability).
2. Linear regression is also a super clean, interpretable baseline for predicting **EPA** in Step 4—each weight immediately tells a coach *"all else equal, how much does this feature shift Expected Points?"*

---

## Under the Hood: Light Math
You already know this equation from Algebra I!
$$\hat{y} = m x + b$$
In data science, we usually write the slope as $w_1$ (weight) and intercept as $b$ (or $w_0$):
$$\hat{y}_i = w_0 + w_1 x_{i,1} + w_2 x_{i,2} + \dots + w_k x_{i,k}$$
- $y_i$ = actual value for play $i$
- $\hat{y}_i$ = our line's predicted value for play $i$ (the "hat" means *prediction*)
- $r_i = y_i - \hat{y}_i$ = **residual** (mistake on play $i$)
- **Sum of Squared Errors (SSE) Loss:**
  $$\text{Loss} = \sum_{i=1}^{N} (y_i - \hat{y}_i)^2$$
The computer finds the exact weights $(w_0, w_1, \dots, w_k)$ at the very bottom of this squared-error bowl!

---

## Practice Problems

1. **Compute Residuals & Sum of Squared Errors (SSE):** Your simple line predicts Expected Points using $\hat{y} = 0.05 x - 1.0$, where $x$ is yards from your own goal line. Compute the prediction $\hat{y}$, the residual ($y - \hat{y}$), and the total SSE for these 3 plays:
   - Play 1: $x = 20$, actual $y = 0.5$
   - Play 2: $x = 50$, actual $y = 1.0$
   - Play 3: $x = 80$, actual $y = 4.0$
   <details><summary>Click for step-by-step solution</summary>

   - **Play 1:** $\hat{y} = 0.05(20) - 1.0 = 0.0$. Residual $= 0.5 - 0.0 = +0.5$. Squared $= 0.25$.
   - **Play 2:** $\hat{y} = 0.05(50) - 1.0 = 1.5$. Residual $= 1.0 - 1.5 = -0.5$. Squared $= 0.25$.
   - **Play 3:** $\hat{y} = 0.05(80) - 1.0 = 3.0$. Residual $= 4.0 - 3.0 = +1.0$. Squared $= 1.00$.
   - **Total SSE** $= 0.25 + 0.25 + 1.00 = \mathbf{1.50}$.
   </details>

2. **Which Line Wins?** On the same 4 plays, Line A has residuals `[+1, -1, +1, -1]` and Line B has residuals `[0, 0, 0, +3]`.
   - (a) Which line has the smaller *sum of absolute errors* (ignoring signs)?
   - (b) Which line wins under **Least Squares** (smaller SSE)?
   <details><summary>Click for step-by-step solution</summary>

   - (a) Line A absolute sum $= 1+1+1+1 = 4$; Line B $= 0+0+0+3 = \mathbf{3}$ (Line B has smaller total absolute error).
   - (b) Line A SSE $= 1^2 + (-1)^2 + 1^2 + (-1)^2 = \mathbf{4}$; Line B SSE $= 0 + 0 + 0 + 3^2 = \mathbf{9}$. **Line A wins** under Least Squares because squaring heavily punishes Line B's single big miss of 3!
   </details>

3. **Reading a Football Linear Model:** Suppose a multiple linear regression predicts EPA as:
   $$\widehat{\text{EPA}} = 0.10 - 0.04(\text{yards\_to\_go}) + 0.15(\text{is\_pass})$$
   All else equal, what does this model predict is the difference in EPA between a pass on `3rd & 2` and a pass on `3rd & 12`?
   <details><summary>Click for step-by-step solution</summary>

   The distance increases by $10$ yards, and each extra yard to go changes EPA by $-0.04$:
   $$10 \times (-0.04) = \mathbf{-0.40 \text{ EPA}}$$
   (You can verify: `3rd & 2` gives $0.10 - 0.08 + 0.15 = +0.17$; `3rd & 12` gives $0.10 - 0.48 + 0.15 = -0.23$; difference $= -0.40$.)
   </details>

---

## Quick Quiz

1. **What is a *residual* in linear regression?**
   - A) The slope of the best-fit line
   - B) The vertical gap between the actual value and the line's predicted value ($y - \hat{y}$)
   - C) The horizontal distance between two data points
   - D) The average of all $x$ values

2. **Why do we square residuals before adding them up?**
   - A) So positive and negative errors don't cancel out, and big mistakes get punished more than small ones
   - B) Because residuals are always negative
   - C) To make the numbers smaller
   - D) Because straight lines only work with squared numbers

3. **True or False:** Least Squares regression is very sensitive to extreme outlier points (like one freak 99-yard fumble return) because squaring turns a large error into a massive penalty.

4. **In $\hat{y} = w_0 + w_1 x_1 + w_2 x_2$, what does the "hat" on $\hat{y}$ mean?**
   - A) The maximum possible value of $y$
   - B) The actual recorded outcome
   - C) The model's *predicted* value
   - D) The squared error

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Residual = Actual minus Predicted.
2. **A** — Squaring eliminates sign cancellation and penalizes large misses more heavily.
3. **True** — One residual of 10 adds $10^2 = 100$ to SSE, pulling the line toward it.
4. **C** — In statistics and ML, a "hat" ($\hat{y}$, $\hat{p}$) always denotes an estimate or prediction.
</details>
