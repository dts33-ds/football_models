# 006 — Decision Trees (Playbook Flowcharts)

## The Big Idea
Linear and logistic regressions assume every clue pushes the prediction in one steady direction (e.g., *"more yards to go always means more passing"*). Real football isn't always that simple! Sometimes clues **interact**—for example, *3rd & 8* usually screams PASS, **unless** you're up by 14 with 2 minutes left, in which case you might run to burn clock.

A **Decision Tree** learns an automatic **"If-Then" flowchart** straight from the data—just like a coach's play-calling chart!

---

## The Intuition: Playing "20 Questions" with Football Clues

Imagine trying to guess whether an offense will pass by asking one Yes/No question at a time:

```mermaid
flowchart TD
    A["Root: Yards to Go >= 6?"] -->|Yes| B["Score Diff >= +10?"]
    A -->|No| C["Score Diff <= -4?"]
    B -->|Yes| D["Clock-Kill Zone\n~42% Pass"]
    B -->|No| E["Heavy Pass Zone\n~86% Pass"]
    C -->|Yes| F["Trailing Short-Yardage\n~68% Pass"]
    C -->|No| G["Run Zone\n~25% Pass"]
```

Look at what the tree just did automatically:
- At the top (**Root Node**), it picks the single Yes/No split that separates Runs from Passes best (`Yards to Go >= 6?`).
- On each branch, it asks a follow-up question (`Score Diff >= +10?` or `Score Diff <= -4?`).
- At the bottom (**Leaf Nodes**), it simply counts what fraction of historical training plays in that box were passes!

### Seeing a Tree as "Playbook Zones"
Visually, every Yes/No split draws a straight horizontal or vertical fence across your data, chopping the game into clean rectangular zones:

![Decision Tree 2D Regions](images/006_decision_tree_regions.png)

### The Catch: One Deep Tree Loves to Overfit
If you let a single tree ask 50 questions in a row, it will keep slicing until every leaf has only 1 or 2 plays—memorizing noise instead of football! That's why we usually keep individual trees **shallow** (just 2 to 5 questions deep), and then combine *many* shallow trees together using **Boosting** (next guide!).

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
In **Step 2**, we compare a straight-line Logistic Regression against a tree-based **Gradient Boosted Model** on the *exact same* situational features first—specifically to test whether football play-calling has strong **non-linear interactions** (like down × distance × score) that a straight line misses, before we even add personnel and formation!

---

## Under the Hood: Light Math
How does the tree decide *which* question to ask first (`Yards to Go >= 6` vs. `Shotgun == True` vs. `Quarter == 4`)?

It tries **every possible split** and picks the one that makes the two resulting groups as **pure** (low-entropy) as possible!
- Suppose before splitting, a group of 100 plays has **Entropy = 1.00** (50 passes, 50 runs — totally mixed).
- After splitting on `Yards to Go >= 6`:
  - Left box (40 plays): 10 passes, 30 runs → Entropy = $0.81$
  - Right box (60 plays): 50 passes, 10 runs → Entropy = $0.65$
- Weighted average entropy after the split:
  $$\text{New Entropy} = \frac{40}{100}(0.81) + \frac{60}{100}(0.65) = 0.714$$
- **Information Gain** $= 1.00 - 0.714 = \mathbf{0.286}$!

The tree simply picks the feature and cutoff with the **biggest Information Gain** (biggest drop in impurity), then repeats inside each child box until it hits its maximum depth.

---

## Practice Problems

1. **Trace the Flowchart:** Using the Decision Tree flowchart at the top of this guide, find the predicted Pass % for each play:
   - (a) `3rd & 8`, Score Differential = `-3` (trailing by 3)
   - (b) `2nd & 3`, Score Differential = `+7` (leading by 7)
   - (c) `3rd & 9`, Score Differential = `+14` (leading by 14)
   <details><summary>Click for step-by-step solution</summary>

   - **(a)** `Yards to Go >= 6?` → Yes (`8 >= 6`). `Score Diff >= +10?` → No (`-3 < 10`). **Heavy Pass Zone (~86% Pass)**.
   - **(b)** `Yards to Go >= 6?` → No (`3 < 6`). `Score Diff <= -4?` → No (`+7 > -4`). **Run Zone (~25% Pass)**.
   - **(c)** `Yards to Go >= 6?` → Yes (`9 >= 6`). `Score Diff >= +10?` → Yes (`+14 >= 10`). **Clock-Kill Zone (~42% Pass)**.
   </details>

2. **Pick the Winning Split (Information Gain):** You have 100 plays with starting Entropy = `1.00`. You are testing two possible first questions:
   - **Split A (`Shotgun?`):** Left box (50 plays, Entropy = `0.60`), Right box (50 plays, Entropy = `0.60`).
   - **Split B (`Home Team?`):** Left box (50 plays, Entropy = `0.98`), Right box (50 plays, Entropy = `0.98`).
   
   Calculate the **Information Gain** of each split. Which question does the tree choose?
   <details><summary>Click for step-by-step solution</summary>

   - **Split A:** New Entropy $= 0.5(0.60) + 0.5(0.60) = 0.60$. Information Gain $= 1.00 - 0.60 = \mathbf{0.40}$.
   - **Split B:** New Entropy $= 0.5(0.98) + 0.5(0.98) = 0.98$. Information Gain $= 1.00 - 0.98 = \mathbf{0.02}$.
   - The tree picks **Split A (`Shotgun?`)** because it drops uncertainty 20× more than `Home Team?`!
   </details>

---

## Quick Quiz

1. **What is the biggest advantage of a Decision Tree over a simple linear model?**
   - A) It automatically captures "if-then" interactions (like *3rd & 8 = pass, UNLESS up by 14 late*)
   - B) It can never overfit
   - C) It doesn't need any training data
   - D) It always produces a smooth curved line

2. **What does a Decision Tree try to maximize when choosing its next Yes/No split?**
   - A) The number of plays in the dataset
   - B) Information Gain (the biggest drop in entropy / impurity)
   - C) The depth of the tree
   - D) The learning rate

3. **True or False:** Allowing a single Decision Tree to grow 50 levels deep until every leaf has only 1 play is a great way to avoid overfitting.

4. **Visually, what shape do a Decision Tree's splits draw on a 2D feature graph?**
   - A) Circles
   - B) Diagonal curves
   - C) Axis-aligned horizontal and vertical fences (rectangles)
   - D) Spirals

<details><summary>Click for Quiz Answer Key</summary>

1. **A** — Branching lets trees model non-linear feature interactions naturally.
2. **B** — Each split tries to make the child groups as pure (low-entropy) as possible.
3. **False** — A 50-level tree memorizes every training play and severely **overfits**!
4. **C** — Each rule (`feature >= cutoff`) slices cleanly parallel to an axis, forming rectangular boxes.
</details>
