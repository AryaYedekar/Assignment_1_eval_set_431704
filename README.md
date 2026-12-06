# Assignment 1 — Detecting Scientific Conflicts with Prompting

This project contains three scientific paper pairs, their reference (gold-label) JSON files, two prompting strategies, example model outputs, a manual evaluation, and a small script for rerunning the prompting experiment.

## Project structure

```text
assignment1_submission/
├── data/
│   ├── pairs.json                    # fixed paper excerpts used by both prompts
│   ├── gold_labels_power.json
│   ├── gold_labels_mozart.json
│   ├── gold_labels_minimum_wage.json
│   └── experiment_results.json       # six ChatGPT outputs + manual evaluation
├── prompts/
│   ├── strategy_1_zero_shot.txt
│   └── strategy_2_evidence_first.txt
├── src/
│   └── run_prompts.py                # reruns both strategies for all pairs
├── report/
│   ├── assignment1_report.md
│   └── assignment1_report.pdf
├── requirements.txt
└── README.md
```

## Paper pairs and full-text PDFs

1. **Power posing (replication failure)**
   - Carney, D. R., Cuddy, A. J. C., & Yap, A. J. (2010). *Power Posing: Brief Nonverbal Displays Affect Neuroendocrine Levels and Risk Tolerance*. Psychological Science, 21(10), 1363–1368. [DOI](https://doi.org/10.1177/0956797610383437) · [Full-text PDF](https://www2.psych.purdue.edu/~gfrancis/Classes/PSY392/CarneyEtAl2010.pdf)
   - Ranehill, E., Dreber, A., Johannesson, M., Leiberg, S., Sul, S., & Weber, R. A. (2015). *Assessing the Robustness of Power Posing: No Effect on Hormones and Risk Tolerance in a Large Sample of Men and Women*. Psychological Science, 26(5), 653–656. [DOI](https://doi.org/10.1177/0956797614553946) · [Full-text PDF](https://www.zne.uzh.ch/dam/jcr%3Ae5fc4c3c-d50e-4aa9-96ab-4389e426d20d/Psychological%20Science-2015-Ranehill-0956797614553946.pdf)

2. **Mozart effect (contradictory results)**
   - Rauscher, F. H., Shaw, G. L., & Ky, K. N. (1993). *Music and spatial task performance*. Nature, 365, 611. [DOI](https://doi.org/10.1038/365611a0) · [Full-text PDF](https://www.uwosh.edu/psychology/wp-content/uploads/sites/203/2020/11/Rauscher_Shaw-Ky_1993.pdf)
   - Steele, K. M., Bass, K. E., & Crook, M. D. (1999). *The Mystery of the Mozart Effect: Failure to Replicate*. Psychological Science, 10(4), 366–369. [DOI](https://doi.org/10.1111/1467-9280.00169) · [Full-text PDF](https://moodle2.units.it/pluginfile.php/413723/mod_resource/content/3/Steele1999AgainstMozartEffect.pdf)

3. **Minimum wage and fast-food employment (methodological disagreement)**
   - Card, D., & Krueger, A. B. (1994). *Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania*. American Economic Review, 84(4), 772–793. [DOI](https://doi.org/10.2307/2118030) · [Full-text PDF](https://gabriel-zucman.eu/files/teaching/CardKrueger94.pdf)
   - Neumark, D., & Wascher, W. (1995). *The Effect of New Jersey's Minimum Wage Increase on Fast-Food Employment: A Re-Evaluation Using Payroll Records*. NBER Working Paper 5224. [DOI](https://doi.org/10.3386/w5224) · [Full-text PDF](https://www.nber.org/system/files/working_papers/w5224/w5224.pdf)

## Run the experiment again

Python 3.10+ is recommended.

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-api-key"
python src/run_prompts.py --model gpt-4.1
```

For an OpenAI-compatible local endpoint:

```bash
export OPENAI_API_KEY="local-not-required"
python src/run_prompts.py --model your-model --base-url http://localhost:1234/v1
```

The script reads the same fixed paper excerpts for both strategies and writes six fresh JSON responses to `data/rerun_outputs.json`. It does not overwrite the recorded example outputs or gold labels.

## How the evaluation was done

The recorded experiment outputs in `data/experiment_results.json` were generated with ChatGPT (GPT-6) in this session using the two prompts in `prompts/`. Each response was compared manually with the corresponding gold label on (1) conflict type, (2) conflicting claim, and (3) explanation quality (1–5). The local script is provided to reproduce the experiment with an available OpenAI-compatible model; fresh runs may differ by model and version.

## Important scope note

The assignment asks for abstracts or relevant main sections to be supplied consistently across prompting strategies. `data/pairs.json` therefore contains short, fixed evidence excerpts/paraphrases for each paper. The complete papers are linked above for verification and for the next assignment. The minimum-wage pair is deliberately classified as a methodological disagreement because the studies use different employment data sources and samples; the 1995 Neumark–Wascher item is an NBER working paper, not the later 2000 journal comment.
