# 010 — Feature Importances & Shapley (SHAP) Values

## The Big Idea
A Gradient Boosted model with 200 decision trees can make super accurate predictions—but if you show a coach a black box that says *"24% chance of pass"* without explaining **why**, they won't trust it.

**Feature Importance** tells us which clues matter most across the *entire season*. **SHAP (Shapley) Values** go even further: they break down *one specific play's prediction* into exact credit for each clue—so you can see *why* the model predicted 24%!

---

## The Intuition: Splitting Credit Fairly on a Team

Imagine 4 clues teamed up to convince our model that a play is very likely to be a **Run** (lowering the pass probability from the **56%** league average all the way down to **24%**):
1. `21 Personnel` (2 RBs, 1 TE — heavy run bodies)
2. `2nd & 2` (short yardage)
3. `Trailing by 6 in Q3` (actually pushes *toward* passing!)
4. `Under Center` alignment

**SHAP Values** come from game theory (invented by Nobel Prize winner Lloyd Shapley). The idea is super intuitive:
> **To measure how much credit Clue A deserves, test what the model predicts *with* Clue A vs. *without* Clue A—averaged across all possible combinations of the other clues!**

### 1. Local Explanation: Explaining *One* Play (Waterfall Chart)
For a single play, every clue gets a **plus or minus push** (in probability or EPA). Start at the league average, add each clue's push one by one, and you land **exactly** on the model's final prediction!

![SHAP Waterfall Chart](images/010_shap_waterfall.png)

Look how easy it is to explain this play to a coach:
*"Normally NFL teams pass 56% of the time. Lining up in 21 personnel (-24%), facing 2nd & 2 (-12%), and going under center (-6%) screamed Run, even though trailing by 6 pushed it back up (+10%). That's why our model only expected a 24% chance of a pass—so throwing here was a major disguise!"*

### 2. Global Explanation: Which Clues Matter Most Overall?
Now take the **absolute value** (ignore the plus/minus sign) of each clue's SHAP push across all 30,000 plays in the season, and average them!
- A clue that regularly moves predictions by $\pm 20\%$ has **high global importance**.
- A clue that barely nudges predictions by $\pm 1\%$ (like mild wind) has **low global importance**.

![Global Feature Importance Bars](images/010_feature_importance_bars.png)

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
This directly powers **Step 5 (Feature Importances and Gradients)** and **Coaching Question #2** (*"Which factors explain when surprising the opponent will be more or less effective?"*):
- Running SHAP on our **Propensity Model** shows *which* pre-snap cues create the strongest run/pass expectation (making disguise possible).
- Running SHAP on our **Advantage Model** ($\widehat{\text{Adv}}(X_i)$) shows *which situations* (down, distance, personnel, field position, score) make a disguised play pay off the most!

---

## Under the Hood: Light Math
The single coolest mathematical property of SHAP values is **Additivity** (they always add up with zero leftovers!):

$$\text{Model Prediction}(x_i) = \text{Base Value} + \phi_1 + \phi_2 + \dots + \phi_k$$

Where:
- **Base Value** = the average prediction across the whole dataset (e.g., `56%` pass)
- $\phi_j$ (Greek letter *phi*) = the **SHAP value** of feature $j$ on play $i$
- **Global Importance** of feature $j$ across $N$ plays = average size of its push:
  $$\text{Importance}_j = \frac{1}{N} \sum_{i=1}^{N} |\phi_{i,j}|$$

*(Why do we take $|\phi_{i,j}|$ instead of plain $\phi_{i,j}$? Because if `Yards to Go` pushes Pass Probability up by $+25\%$ on 3rd & 10 and down by $-25\%$ on 3rd & 1, the plain average would cancel out to $0$—even though `Yards to Go` is the most important feature in football!)*

---

## Practice Problems

1. **Verify SHAP Additivity:** Suppose our Pass Probability model has a **Base Value** of `56%`. On a specific `3rd & 11` play, the SHAP values are:
   - `Yards to Go = 11`: `+24%`
   - `Down = 3rd`: `+12%`
   - `Shotgun Formation`: `+5%`
   - `Leading by 14`: `-9%`
   
   What is the model's final predicted pass probability for this play?
   <details><summary>Click for step-by-step solution</summary>

   Just add them up from the Base Value:
   $$56\% + 24\% + 12\% + 5\% - 9\% = \mathbf{88\% \text{ Pass}}$$
   </details>

2. **Compute Global Importance (Why Absolute Value Matters):** Across 4 plays, the SHAP values for `Yards to Go` are `[+20%, -20%, +16%, -16%]`, and for `Wind Speed` are `[+2%, +2%, +2%, +2%]`.
   - (a) What is the *plain average* of `Yards to Go`'s SHAP values? Why is that misleading?
   - (b) What is the *average absolute value* ($\text{mean}|\phi|$) for `Yards to Go` vs. `Wind Speed`? Which feature actually matters more?
   <details><summary>Click for step-by-step solution</summary>

   - (a) Plain average for `Yards to Go` $= \frac{20 - 20 + 16 - 16}{4} = \mathbf{0\%}$—totally misleading because big upward pushes and big downward pushes canceled out!
   - (b) Global importance ($\text{mean}|\phi|$):
     - `Yards to Go`: $\frac{20 + 20 + 16 + 16}{4} = \mathbf{18\%}$
     - `Wind Speed`: $\frac{2 + 2 + 2 + 2}{4} = \mathbf{2\%}$
     
     `Yards to Go` is **9× more important** than `Wind Speed`!
   </details>

---

## Quick Quiz

1. **What is the difference between a *local* SHAP explanation and a *global* feature importance chart?**
   - A) Local explains *one specific play*, while global summarizes which clues matter most *across the whole dataset*
   - B) Local only uses home games, while global uses away games
   - C) Global is always negative
   - D) There is no difference

2. **Which mathematical property guarantees that a SHAP waterfall chart starts at the Base Value and lands *exactly* on the model's prediction?**
   - A) Symmetry
   - B) Additivity ($\text{Prediction} = \text{Base} + \phi_1 + \phi_2 + \dots + \phi_k$)
   - C) Overfitting
   - D) Least Squares

3. **True or False:** A feature with a *negative* SHAP value on a play (like `-24%` for `21 Personnel`) means that feature was useless on that play.

4. **How do we turn play-by-play SHAP values into a single Global Feature Importance score for each feature?**
   - A) Multiply all SHAP values together
   - B) Take the maximum value only
   - C) Average the *absolute values* $|\phi|$ across all plays
   - D) Drop all negative SHAP values

<details><summary>Click for Quiz Answer Key</summary>

1. **A** — Waterfall charts explain individual plays; global bars summarize average impact across the season.
2. **B** — Additivity ensures all feature contributions sum cleanly with zero leftovers.
3. **False** — A `-24%` SHAP value means it was **hugely** influential—it strongly pushed the prediction *away* from Pass (toward Run)!
4. **C** — Averaging $|\phi|$ measures how strongly a feature moves predictions in *either* direction without cancellation.
</details>
