# Offense Disguise Value

## Executive Summary
Is a "disguised" play more effective than a "traditional" play?  Offensive alignments are traditionally designed to optimize for their intended play, for example a formation with additional heavy bodies in the box are effective at providing run blocking and opening up running lanes.  However, it is also obvious to a defense.  The question we would want to answer is: if an offense sets up in a formation more associated with running than passing (or vice versa), under what conditions is it more advantageous to do the opposite action vs the traditional action?

## Value Proposition for Coaches
A college or NFL coach should be interested in this analysis because the methodology and analysis can answer the following actionable questions:
1. Can I identify which teams have a higher or lower propensity for surprise plays?  Coaches should be more inclined to call all-out pass or run defensive plays against predictable opponents.
2. Which factors explain when surprising the opponent will be more or less effective?  This can help coaches decide when to try to catch them off guard.
3. In terms of the advantage gained in units of expected points added, what is the marginal value of a disguised play—and as a theoretical upper bound, how much better would a surprise-optimal policy be vs. taking the baseline expected action every time?
4. Based on my estimated optimal policy, which teams' actual policies are better or worse than the league average?

If we can produce a model that can estimate the advantage of disguising a formation, a coach can use this to identify the circumstances under which they should try to disguise their play vs. line up optimally.

## What I Learn From This Project
- The importance of a structured and reproducible research process.
- Proper data curation, train-test splits to avoid future lookahead.
- Improved familiarity with tools like Python, polars, sklearn and plotly.
- Losses and gradients.
- Linear and logistic regressions.
- Trees, Boosting, Gradient Boosting methods.
- Cross-entropy loss.
- Bellman equations and bootstrapping.
- Feature importances analysis, such as Shapley scores.

## Analysis Plan

### Caveats and Simplifications
- **Exclude field goal and punt situations.** We can determine a rule based on down and initial alignments.  Let's just focus on the run/pass question.
- **Ignore defensive alignments.** This is for two reasons.  First, defensive alignments are often designed to be deceiving.  I do not have good data for post-snap actions by the defense, e.g. in a cover 4 are the safeties coming into the box to provide run support or staying high?  Second, the defensive alignment decision is a response to offensive personnel and not actionable in a one-period decision model.  
- **Selection bias (audibles and unobserved matchups).** Offenses often "disguise" a play selectively—for example, checking to a pass out of heavy personnel only when they see a loaded box or favorable 1-on-1 matchup. Without full defensive alignment/coverage data, estimated disguise value will partially reflect this selection effect rather than pure surprise.
- **No counterfactual simulation & equilibrium upper bound.** Properly estimating a full optimal policy requires modeling both state transitions (this is an MDP/SARSA problem where each play changes the next game state) and opponent adaptation (a mixed-strategy equilibrium: if an offense always disguises, defenses adjust and the surprise disappears). Summing play-level optimal vs. expected estimates therefore represents a **theoretical upper bound**; in practice, we should emphasize **marginal value** (the EPA gain of an additional disguised play at current league frequencies, plus checking for diminishing returns among high-disguise teams).

### Step 1: Data Collection
- Data sourced from `nflverse` play-by-play data.
- We can use ~7-8 years of data, with a strict temporal split (exact cutoffs subject to participation data availability):
    - 6 years of in-sample data for training (2019-2024).
    - 2 years of out-of-sample data for validation (2025-2026).
- Normal offensive snaps only.  Only run or pass plays.  No spikes, kneels, two-point tries, no-play penalties, fake field goals or fake punts.
- Normal data cleaning: filter out rows with bad/missing data or rows without valid EPA (Expected Points Added) values.

#### Data Pitfalls & Field Definitions
- **Play-call intent (`is_pass`):** Use `qb_dropback == 1` (or `pass == 1` in `nflverse`), *not* `play_type == "pass"`. Raw `play_type` labels QB scrambles as runs even though a pass was called; verify designed QB runs vs. scrambles using `qb_scramble`.
- **Personnel & formation coverage:** Standard PBP only has coarse flags (`shotgun`, `no_huddle`). True `offense_personnel`, `offense_formation`, and `defenders_in_box` come from the separate `nflverse` `participation` dataset—verify season coverage before locking the split.
- **Penalties:** Drop *no-play* penalties (false starts, offsides), but keep live-play accepted penalties (e.g., DPI, holding) so high-EPA pass plays are not systematically removed.
- **Team IDs (`posteam`):** Exclude `posteam` from the league-average propensity model so team-specific habits don't hide how predictable a team is relative to league norms.
- **Calibration & standard errors:** Check probability calibration (reliability curve / Brier score) before computing log-loss surprise, and use game-clustered standard errors (or block bootstrap by `game_id`) when testing EPA differences.

### Step 2: Pre-Snap Propensity Model
Given various input features such as score differential, time remaining, down and distance, weather, personnel and formation, train a binary classifier to predict run or pass.  This way I do not need to actually know what personnel and formations are meant for runs and passes, I can just rely on the data.

In the models discussed here, the dependent value is a binary variable `is_pass` with values `0` (run) or `1` (pass).

#### Baseline: Situational-Only Linear Model
Train a logistic regression to capture pure baseline state: down and distance, score differential, home/away, time remaining, etc.

#### Enhancement: Residual Gradient-Boosted Model
Fit on top of the baseline model by passing its log-odds ($\text{logit}(\hat{p}_{\text{sit}})$) as the `init_score` / `base_margin` into a gradient-boosted classifier trained with log-loss.  Answer the following questions:
1. Using the *same* features, does a non-linear model add additional predictive capacity?
2. Does adding personnel and alignment information further improve the model?

In both models, the output is $\hat{p}_i = \hat{P}(\text{pass} \mid \text{state})$.

### Step 3: Scoring the Surprise
For each play, we define surprise using binary cross-entropy loss.

$$
\text{Surprise}_i = -\left[ y_i \log(\hat{p}_i) + (1 - y_i)\log(1 - \hat{p}_i) \right]
$$

Using this value we can compute two stats:
1. **Team metric.** Compute the average `Surprise` across all plays per team.  The lower the mean log-loss, the more predictable each offense is.  This in itself is useful to coaches when evaluating their opponents.
2. **Play tagging.**  We tag each play with three labels:
    - **Expected:** $\hat{p}_i > 1-\tau$ for a pass, or $\hat{p}_i < \tau$ for a run. 
    - **Surprise:** $\hat{p}_i > 1-\tau$ for a *run*, or $\hat{p}_i < \tau$ for a *pass*. 
    - **Other:** plays in the middle.

### Step 4: Value and Advantage Estimation
Similar to Q-value learning, the `Expected Points Added` for a given action and state is the reward received for taking the action plus the value (`Expected Points`) of the subsequent state assuming you follow the optimal policy.  We may find it easier to estimate the advantage of one action over another (the difference of the Q-values) rather than estimating the Q-values outright.

To account for any intrinsic bias such as passing plays having higher or lower average EPA than runs, we can look at the relative advantage of a surprise play vs. the expected:

|Bucket|Mean EPA Difference|t-Statistic|Success Rate|
|---|---|---|---|
|Surprise vs. Expected Pass|a|a|a|
|Surprise vs. Expected Run|b|b|b|

We can also look as a function of situational expectations (our linear model) vs. personnel/formation expectations:

|Situational|Personnel|Advantage|
|---|---|---|
|Run|Run|d|
|Run|Pass|d|
|Pass|Run|d|
|Pass|Pass|d|

To extend this 2×2 view into a continuous advantage model (Conditional Average Treatment Effect, or CATE), we can train two separate EPA models—$f_{\text{pass}}(X)$ on pass plays and $f_{\text{run}}(X)$ on run plays (a T-learner)—and estimate the play-level Pass-over-Run advantage as $\widehat{\text{Adv}}(X_i) = f_{\text{pass}}(X_i) - f_{\text{run}}(X_i)$. This lets us hold game state constant and inspect how the advantage shifts with formation disguise.

### Step 5: Feature Importances and Gradients
Given an advantage model, and conditioning on expected run or pass plays, I can answer the questions:
1. Which feature(s) are most important to my model?
2. How sensitive is my prediction output to each input?



## Project Output
The output of this project should be:
- A completely reproducible analysis in the form of a Jupyter notebook.
- Answers to all of the actionable items for coaches, listed at the top of this document. 

## Future Extensions
1. Extending the one-period decision model (what offensive personnel and play do I go with) to a two-period model where the personnel are fixed but the offense may choose a different play based on the observed defensive formation.
2. Building my own `Expected Points Added` model using rewards and Bellman backups.  Mostly educational value for future reinforcement learning projects.