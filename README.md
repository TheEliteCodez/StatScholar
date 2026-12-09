# StatScholar

Introductory college statistics for the **TI-84 Evo Python environment**.

Enter your own data, calculate results, and follow the formulas and worked
substitutions. StatScholar brings probability, statistical inference, regression,
and graphing together in one calculator program: **STAT1**.

## Features

- **Distributions and probability:** normal, binomial, uniform, Student t,
  discrete probability tables, conditional events, counting, and sampling
  without replacement.
- **Descriptive statistics:** raw data, frequency tables, measures of center and
  spread, percentiles, z-scores, and outlier checks.
- **Statistical inference:** confidence intervals, margins of error, sample
  sizes, one- and two-sample tests, paired data, and chi-square tests.
- **Regression and correlation:** fitted equations, predictions, residuals,
  correlation tests, and contextual interpretations of r-squared.
- **Graphs and worked solutions:** labeled plots, rejection regions, p-value
  shading and substituted calculations. Solver answer pages keep results,
  worked calculations, and conclusions without calculator walkthroughs or help text.
- **Study tools:** definitions, statistical concepts, and rules and formulas.

## Install on the calculator

For command-line installation, install the desktop tool once, then load and
start StatScholar with one command:

```sh
python -m pip install -r tools/requirements.txt
python tools/evoctl.py load
```

[EvoCtl](tools/README.md) keeps frequently used helpers in RAM and remaining
compiled helpers in Archive, restores the STAT1 launcher, and verifies the files.
Running `load` again after battery-related RAM loss restores missing RAM files
and reuses matching archived helpers. It also provides
calculator file management, screenshots, CSV import, and device controls.

For browser-based source installation with TI Connect Evo:

1. Download the repository using **Code > Download ZIP** and extract it.
2. Remove the previous StatScholar modules from the calculator before updating;
   overwriting matching filenames can leave obsolete modules behind.
3. Open [TI Connect Evo](https://connectevo.ti.com/) in your browser and connect
   your calculator. Use it to transfer **all root files matching `ST*.py`**
   together, keeping their names. This includes `STAT1.py` and its supporting
   modules. Leave `tests/` and repository documentation on your computer.
4. Restart the calculator's Python environment and run **STAT1**. The Home
   screen shows revision **261205-R23** for this 183-module version.

The program runs directly from the source files. No build step or separate
package is required. Keep the complete module set together when installing
or updating.

For a memory reading, transfer **EVORAM.py** separately and run it after
restarting Python. It shows free, used, and total Python memory in bytes.
Delete EVORAM from the calculator when finished; StatScholar does not use it.

## Find a calculator

Enter the displayed option number, including two-digit choices.

| Home | Calculator | Typical uses |
| --- | --- | --- |
| 1 | Normal distribution | Probabilities, percentiles, cutoffs, empirical rule |
| 2 | Binomial | Wording-based events, model checks, distribution tables |
| 3 | Probability | Counting, conditional events, discrete tables, experiments |
| 4 | Data / stats | Raw lists, frequency tables, categories, comparisons |
| 5 | Graphs / data shape | Scatterplots, boxplots, histograms, shape, outliers |
| 6 | Study / concepts | Definitions, sampling, study design, rules and formulas |
| 7 | Uniform distribution | Probabilities, cutoffs, mean, variance, rectangle graphs |
| 8 | Student t distribution | Probabilities, percentiles, critical values |
| 9 | CLT / sampling distributions | Sample means and proportions |
| 10 | Sample size calculator | Planning for a mean or proportion |
| 11 | Confidence interval / MOE | One or two groups, paired data, margins of error |
| 12 | Z-score calculator | Individual values and sample means |
| 13 | Z* critical value | Confidence, alpha, or area inputs |
| 14 | T* critical value | Confidence, alpha, or area inputs with degrees of freedom |
| 15 | Hypothesis testing | Proportions, means, paired data, chi-square, correlation |
| 16 | Linear regression / correlation | Fit, predict, interpret, and graph |

Use **0** to return or exit a menu. In paged text menus, **Enter** advances and
**minus** returns to the previous page. Calculator screens use Right/Left and
Clear where supported.

### Common workflows

- **Cards:** Home **3 > 1**. For a seven or a heart, choose **3 A OR B**,
  then **1 NUMBER / RANK > 1 EXACTLY**, enter **7**, and choose
  **4 SUIT / COLOR / COIN SIDE > 1 HEARTS** for the second event.
  Single-card results show the counting formula and substituted values.
  Use **9 HAND: MULTIPLE COUNT CONDITIONS** for several requirements on one
  hand, or **10 ORDERED DRAWS / SEQUENCE** when draw order matters. Both support
  replacement choices and **SHOW WORK**. Count conditions can overlap: a seven
  of hearts matches both hearts and sevens. Choose exactly, at least, at most,
  or a range according to the question. A separate seven outside hearts and
  spades can be entered as `7 AND NOT HEARTS AND NOT SPADES`.
- **Dice:** Home **3 > 2** for one or multiple dice.
- **Defective items / Box:** Home **3 > 3**. Choose without replacement,
  replacement after each draw, or an existing probability table.
- **One-way ANOVA:** Home **15 > 10**. Enter alpha and each group's raw
  measurements or mean, sample SD, and size. Review the F test, ANOVA table,
  worked calculations, and rejection/p-value graphs; change alpha without
  re-entering the groups.
- **Fit a regression line:** Home **16 > 1**. Enter paired data manually or
  import paired TI lists. The first page gives the equation, r, r* (critical r),
  significance, slope and r-squared. Results **3** gives the textbook best
  prediction, **4** the residual, **5** slope/r-squared interpretations, and
  **6 SHOW WORK** the full calculations. Use **7** to remove paired rows and
  refit, **8** to compare the fits, and **9** to restore the original data.
  **10 MORE TOOLS** retains the paired work table, graph choices, rounding,
  definitions, and ordinary fitted-line prediction.
- **Test goodness of fit:** Home **15 > 5**. Enter observed counts and choose
  equal expectations, expected counts, or supplied probabilities.
- **Test independence:** Home **15 > 6**. Enter the observed contingency table
  and review the statistic, degrees of freedom, p-value, and conclusion.
- **Analyze paired measurements:** Home **15 > 8** for a test and interval,
  or Home **11 > 8** for a confidence interval.
- **Work with a discrete distribution:** Home **3 > 5** or **4 > 3** for
  custom X/P(X) data, moments, and cumulative probabilities.

Distribution tools reuse entered parameters within a session. Use the menu's
change-parameters option when moving to a different problem. Regression keeps
paired observations together and retains full precision for predictions;
rounding changes the displayed answer.

## Run on a computer

From the repository root, start an interactive session:

```sh
python -B STAT1.py
```

Run the desktop test suite:

```sh
python -B -m unittest discover -s tests
```

StatScholar is fully tested and working on the TI-84 Evo. The desktop test
suite provides regression checks for calculations, menu navigation, and graph
routes.

## Repository layout

| Path | Purpose |
| --- | --- |
| `STAT1.py` | Program entry point |
| Other root `ST*.py` files | Calculator modules; transfer together with `STAT1.py` |
| `EVORAM.py` | Optional Python memory diagnostic |
| `tests/` | Desktop regression tests, workflow replays, and development utilities |
| `LICENSE` | Usage and distribution terms |

## License

Copyright (c) 2026 Gregory King.

StatScholar uses the [Free Use / No Sale License](LICENSE). Personal,
educational, and internal business use is permitted under its terms.
Sale or paid commercialization requires prior written permission.
