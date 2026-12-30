# 008 — Q-Values, Advantages & the Bellman Equation

## The Big Idea
On 90% of football plays, **zero points are scored on that snap**. Yet every coach knows a 25-yard completion on 1st & 10 from your own 40 is *huge*, while a 2-yard loss on 3rd & 3 is *bad*.

How do you assign a point value to a play that didn't score? You use the **Bellman idea**: *the value of where you are right now equals any points you score immediately **plus** the value of where you end up next!*

---

## The Intuition: Football Is a Board Game of States and Actions

In Reinforcement Learning (RL), football is naturally described in four simple words:
- **State ($s$):** The situation before the snap (down, distance, yard line, time, score).
- **Action ($a$):** The play you choose (`Pass` or `Run`).
- **Reward ($R$):** Any points scored *immediately* on that play (usually `0`, or `+7` for a TD, `-7` for a pick-six).
- **Next State ($s'$):** Where the ball ends up after the whistle!

```mermaid
flowchart LR
    S["Start State (s)\n1st & 10 at Own 40\nValue V(s) = +1.5 EP"] -->|"Action (a): Pass"| R["Immediate Points (R = 0)\n+ Next State (s')\n1st & 10 at Opp 35\nValue V(s') = +3.2 EP"]
```

### 1. State Value $V(s)$ and the Bellman Equation
**Expected Points (EP)** is literally a **State Value $V(s)$**: *"Starting from 1st & 10 at your own 40, how many net points do teams score next on average?"* (around `+1.5` points).

The **Bellman Equation** says that the value of any state today is simply:
> **Value Today = Immediate Points Scored + Value of the Next State You Reach**

That immediately explains **Expected Points Added (EPA)**:
$$\text{EPA} = \underbrace{R}_{\text{points on play}} + \underbrace{V(s')}_{\text{value of new spot}} - \underbrace{V(s)}_{\text{value of old spot}}$$

Look at a 25-yard disguised pass that gains no immediate points on the scoreboard, yet is worth **+1.7 Expected Points**:

![Bellman Drive Value on Football Field](images/008_bellman_drive_value.png)

### 2. Q-Values vs. Advantage (CATE)
Now suppose you're the Offensive Coordinator holding your play sheet at state $s$. You have two choices:
- **$Q(s, \text{Pass})$:** The average value you expect if you **Pass** from state $s$.
- **$Q(s, \text{Run})$:** The average value you expect if you **Run** from state $s$.

The **Advantage** (also called **CATE** — *Conditional Average Treatment Effect*) is simply the **gap between the two choices**:
$$\text{Advantage}(s) = Q(s, \text{Pass}) - Q(s, \text{Run})$$

- If $\text{Advantage} > 0$, Passing is better than Running in that situation.
- If $\text{Advantage} < 0$, Running is better than Passing in that situation.

![Q-Values vs Advantage](images/008_q_value_and_advantage.png)

Why is estimating **Advantage** so useful? Because on 3rd & 9, *both* Pass and Run might have low raw values, and on 1st & Goal at the 1, *both* have high raw values—subtracting them cancels out the baseline difficulty of the situation and focuses purely on **which choice is better**!

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
- In **Step 4**, we use `nflverse` EPA (which is already built on the Bellman/Expected Points idea!) to estimate the **Advantage** of a disguised play over an expected play—both via a 2×2 table (`Situational × Personnel`) and via a **T-learner** ($f_{\text{pass}}(X) - f_{\text{run}}(X)$).
- In **Future Extensions #2**, you can even build your *own* Expected Points table from scratch using Bellman backups (working backwards from touchdowns/field goals to update every yard line's value)!

---

## Under the Hood: Light Math
Here are the three famous RL formulas—notice they're just addition, subtraction, and averages!

1. **Bellman Equation (for a policy):**
   $$V(s) = \text{Average}\Big[\, R + V(s') \,\Big]$$
   *(In long games or finance, people multiply $V(s')$ by a discount factor $\gamma \le 1$; within a single football drive, $\gamma = 1$ because a touchdown 3 plays from now is still worth 7 points!)*

2. **Action Value ($Q$-value):**
   $$Q(s, a) = \text{Average}\Big[\, R + V(s') \;\big|\; \text{starting at } s \text{ and taking action } a \,\Big]$$

3. **Pass-over-Run Advantage (CATE):**
   $$\text{Adv}(s) = Q(s, \text{Pass}) - Q(s, \text{Run})$$
   And notice how EPA connects directly to $Q$:
   $$\text{Average EPA of action } a \text{ in state } s = Q(s, a) - V(s)$$

---

## Practice Problems

1. **Compute EPA for Three Plays:** Use $\text{EPA} = R + V(s') - V(s)$:
   - **Play A (Touchdown):** Start at `1st & Goal at Opp 5` ($V(s) = +5.2$). You score a TD + XP ($R = +7.0$, drive ends so $V(s') = 0$).
   - **Play B (Sack):** Start at `2nd & 5 at Midfield` ($V(s) = +2.3$). Sacked for -8 yards → `3rd & 13 at Own 42` ($V(s') = +0.5$, $R = 0$).
   - **Play C (Pick-Six):** Start at `1st & 10 at Own 25` ($V(s) = +1.0$). Defense returns interception for a TD ($R = -7.0$, $V(s') = 0$).
   <details><summary>Click for step-by-step solution</summary>

   - **Play A:** $\text{EPA} = 7.0 + 0 - 5.2 = \mathbf{+1.8}$ (you were already expected to score ~5.2 points from the 5-yard line, so finishing the TD adds +1.8).
   - **Play B:** $\text{EPA} = 0 + 0.5 - 2.3 = \mathbf{-1.8}$.
   - **Play C:** $\text{EPA} = -7.0 + 0 - 1.0 = \mathbf{-8.0}$ (you gave up 7 points *and* erased your +1.0 expected points!).
   </details>

2. **T-Learner Advantage (CATE) Calculation:** You train two EPA models: $f_{\text{pass}}(X)$ and $f_{\text{run}}(X)$. On `2nd & 2` in `21 Personnel`, they predict:
   - $f_{\text{pass}}(X) = +0.22$ EPA
   - $f_{\text{run}}(X) = +0.04$ EPA
   
   (a) What is the estimated Pass-over-Run Advantage (CATE)?
   (b) Why shouldn't a coach conclude from this that they should pass **100%** of the time on `2nd & 2` in `21 Personnel`?
   <details><summary>Click for step-by-step solution</summary>

   - (a) $\widehat{\text{Adv}} = +0.22 - 0.04 = \mathbf{+0.18 \text{ EPA}}$.
   - (b) Because of **opponent adaptation (equilibrium)**! Passing out of `21 Personnel` works *because* the defense expects a run. If you pass 100% of the time, defenses will play coverage and the `+0.18` advantage will disappear.
   </details>

---

## Quick Quiz

1. **In football terms, what does the Bellman Equation say the value of your current field position $V(s)$ equals?**
   - A) Only the points scored on the very next snap
   - B) Average of `(Immediate points scored + Value of the next state you reach)`
   - C) Total yards gained so far in the game
   - D) The quarterback's completion percentage

2. **What is the difference between a State Value $V(s)$ and a Q-Value $Q(s, a)$?**
   - A) $V(s)$ is the value of a situation *overall*, while $Q(s, a)$ is the value of taking a *specific action* (like Pass vs. Run) from that situation
   - B) $Q(s, a)$ is always negative
   - C) $V(s)$ only applies to 4th down
   - D) They are completely unrelated

3. **True or False:** A play that scores 0 immediate points on the scoreboard can still have a large positive EPA.

4. **What does CATE (`Conditional Average Treatment Effect`) measure in our project?**
   - A) The average yards gained on all plays
   - B) The expected difference in EPA between Passing and Running *in a specific pre-snap state $X$* ($Q(s, \text{Pass}) - Q(s, \text{Run})$)
   - C) The number of plays in a drive
   - D) The probability of a turnover

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Value today = immediate reward + value of where you land next.
2. **A** — $Q(s, a)$ evaluates a specific `(state, action)` pair.
3. **True** — Moving from Own 40 ($+1.5$ EP) to Opp 35 ($+3.2$ EP) gives $+1.7$ EPA even with $R = 0$!
4. **B** — CATE is simply the state-specific Advantage of one action over the other.
</details>
