# 009 — Bootstrapping (Measuring Uncertainty by Resampling)

## The Big Idea
Suppose your analysis finds that "Disguised Passes gain **+0.11 EPA** more than Expected Runs." A sharp coach will immediately ask: **"Is that real, or did you just get lucky with a few big plays?"**

**Bootstrapping** is a brilliantly simple computer trick for answering that question—without needing any scary statistics formulas! You pretend your dataset is the whole universe, **draw thousands of "alternate-universe seasons" from it by sampling with replacement**, and see how much your answer bounces around.

---

## The Intuition: The Ticket Hat Experiment

Imagine you have **500 NFL games** in your validation set. Write each game's ID on a raffle ticket and toss all 500 tickets into a giant hat.

Now create **one fake "bootstrap" season**:
1. Reach into the hat, pull out a ticket, write down that game—**and put the ticket BACK in the hat!** (This is called **sampling with replacement**.)
2. Repeat 500 times. Some games will appear twice or three times; some games won't appear at all.
3. Compute your statistic (e.g., `Mean EPA Advantage of Disguised Plays`) on this resampled season.

Now tell Python to do that **2,000 times in 1 second!**

```mermaid
flowchart LR
    D["Original Dataset\n(500 Games)"] -->|"Sample 500 games\nWITH replacement"| B1["Resampled Season #1\nAvg Advantage = +0.09"]
    D -->|"Sample 500 games\nWITH replacement"| B2["Resampled Season #2\nAvg Advantage = +0.14"]
    D -->|"Repeat 2,000×"| B3["Resampled Season #2,000\nAvg Advantage = +0.07"]
    B1 --> H["Plot All 2,000 Answers\n-> 95% Confidence Range!"]
    B2 --> H
    B3 --> H
```

Look at the histogram of all 2,000 resampled answers:
- If almost all 2,000 answers sit comfortably **above zero** (say, 95% of them fall between `+0.035` and `+0.185`), you can be confident the advantage is **real**!
- If the middle 95% of answers stretches from `-0.08` to `+0.25` (crossing zero!), then the `+0.11` could easily just be **random football luck** (a couple of tipped passes or broken tackles).

![Bootstrap Distribution](images/009_bootstrap_distribution.png)

### Football Pro-Tip: Resample *Games*, Not Individual Plays!
Notice we put **games** (not individual plays) into the hat! That's called **Block Bootstrapping** (by `game_id`). Why? Because plays inside the same game aren't independent—they share the same weather, same matchup, same wind, and same injured cornerback. Resampling whole games gives you a much more honest confidence interval.

---

## How This Shows Up in `01_DISGUISE_VALUE.md`
In **Step 4**, EPA is famously noisy (one 75-yard touchdown or pick-six can swing an average wildly). Instead of trusting a basic textbook t-test that assumes every play is independent and bell-curved, we can **block-bootstrap by `game_id`** to put honest 95% error bars around every EPA and Success Rate difference we show to coaches!

---

## Under the Hood: Light Math
All you need is **percentiles** (sorting a list of numbers from smallest to largest)!

Suppose you run $B = 2{,}000$ bootstrap resamples and collect 2,000 estimates: $\hat{\theta}_1, \hat{\theta}_2, \dots, \hat{\theta}_{2000}$.
1. **Sort them** from smallest to largest.
2. **Cut off the bottom 2.5%** (the 50th smallest number) and **the top 2.5%** (the 1,950th number).
3. The remaining middle **95%** is your **95% Bootstrap Confidence Interval**:
   $$\text{CI}_{95\%} = \Big[\, P_{2.5}(\hat{\theta}),\;\; P_{97.5}(\hat{\theta}) \,\Big]$$
- If $0$ is **outside** $[\, P_{2.5}, P_{97.5} \,]$, the result is statistically significant at the 5% level!

*(Fun fact: The name "bootstrapping" comes from the old tall tale of Baron Munchausen "pulling himself up by his own bootstraps"—using the data itself to measure its own uncertainty!)*

---

## Practice Problems

1. **Build a Mini Bootstrap Confidence Interval:** Suppose you ran 20 tiny bootstrap resamples of Disguised Pass EPA Advantage and sorted all 20 results from smallest to largest:
   ```text
   -0.02, +0.01, +0.03, +0.04, +0.05, +0.06, +0.07, +0.08, +0.08, +0.09,
   +0.10, +0.10, +0.11, +0.12, +0.13, +0.14, +0.15, +0.16, +0.18, +0.21
   ```
   To form a **90% confidence interval**, drop the **bottom 5%** (1 number) and the **top 5%** (1 number).
   - (a) What is your 90% confidence interval?
   - (b) Does this interval include `0`? What does that suggest?
   <details><summary>Click for step-by-step solution</summary>

   - (a) Dropping `-0.02` (bottom 5%) and `+0.21` (top 5%) leaves **`[+0.01, +0.18]`**.
   - (b) **No**, `0` is outside `[+0.01, +0.18]`! That suggests the positive disguise advantage is unlikely to be pure luck (at the 90% confidence level).
   </details>

2. **Interpret Two Confidence Intervals for a Coach:**
   - Disguised Pass Advantage: `95% CI = [+0.05, +0.19]` EPA
   - Disguised Run Advantage: `95% CI = [-0.07, +0.11]` EPA
   
   Which finding can you confidently recommend to a coaching staff, and how should you describe the other one?
   <details><summary>Click for step-by-step solution</summary>

   - **Disguised Pass** is clearly positive (entire 95% interval is above zero) — solid evidence of a real advantage.
   - **Disguised Run** crosses zero (`-0.07` to `+0.11`) — tell the coach the data is inconclusive so far; the small positive average could just be random noise.
   </details>

---

## Quick Quiz

1. **What does "sampling with replacement" mean when bootstrapping 500 games?**
   - A) Throwing away games with bad weather
   - B) Picking a game, recording it, and putting it *back* in the hat so it can be picked again
   - C) Splitting the 500 games in half
   - D) Sorting the games by date

2. **What would happen if you sampled all 500 games *without* replacement?**
   - A) Your confidence interval would be wider
   - B) Every single resample would contain the exact same 500 games and give the exact same answer!
   - C) The average would become zero
   - D) Python would crash

3. **True or False:** Resampling whole **games** (`block bootstrap by game_id`) is better than resampling individual **plays** in football because plays within the same game share weather, matchups, and game script.

4. **To build a *95%* bootstrap confidence interval from 1,000 sorted bootstrap estimates, which percentiles do you take?**
   - A) 0th and 100th
   - B) 5th and 95th
   - C) 2.5th and 97.5th
   - D) 25th and 75th

<details><summary>Click for Quiz Answer Key</summary>

1. **B** — Putting tickets back in the hat creates varied alternate-universe seasons.
2. **B** — Without replacement, drawing 500 of 500 just reproduces the original dataset every time.
3. **True** — Plays in the same game are correlated, so game-level block bootstrapping gives more honest error bars.
4. **C** — Leaving 2.5% off the bottom and 2.5% off the top captures the middle 95%.
</details>
