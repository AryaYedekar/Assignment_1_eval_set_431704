# Assignment 1: Detecting Scientific Conflicts with Prompting

## Paper selection and reference labels

I selected three pairs from psychology, cognitive science, and labor economics. The papers address the same research question within each pair but report materially different findings. Full-text PDF links and bibliographic details for all six papers are provided in the project README.

| Pair | Main disagreement | Gold-label type |
|---|---|---|
| Carney et al. (2010) vs. Ranehill et al. (2015) | Whether power posing changes hormones and behavioral risk-taking | `replication_failure` |
| Rauscher et al. (1993) vs. Steele et al. (1999) | Whether Mozart listening temporarily improves spatial reasoning | `contradictory_results` |
| Card & Krueger (1994) vs. Neumark & Wascher (1995) | Whether the New Jersey minimum-wage increase reduced fast-food employment | `methodological_disagreement` |

The gold labels were prepared by comparing the reported results and study designs. For power posing, the original study (N=42) reported hormonal and risk-taking effects, while the larger conceptual replication (N=200) found no significant effects on hormones or behavioral tasks. Both papers did report an effect on self-reported feelings of power. For the Mozart effect, Rauscher et al. reported better spatial-task scores after Mozart listening (F(2,35)=7.08, p=0.002), while Steele et al.'s replication attempt found no statistically or practically meaningful effect. For minimum wage, Card and Krueger's telephone-survey study of 410 restaurants reported a relative employment gain of about 13%; Neumark and Wascher's payroll-record re-evaluation using 230 restaurants estimated a statistically significant relative decline of 4.6%. This last pair is classified as methodological because the data sources and samples differ.

## Prompting strategies

Both strategies received exactly the same fixed text for each paper pair. **Strategy 1 (zero-shot)** directly asked the model to return JSON containing the disputed claim, one conflict category, and a 2–4 sentence explanation. **Strategy 2 (evidence-first)** instructed the model to extract each paper's question, design/sample, outcome, and result before comparing the evidence and selecting a category. The complete prompts are in `prompts/`.

## Results and evaluation

The model used for the recorded test was ChatGPT (GPT-6). Outputs and manual evaluations are stored in `data/experiment_results.json`.

| Pair | Strategy | Type correct? | Claim correct? | Explanation (1–5) |
|---|---|---:|---:|---:|
| Power posing | Zero-shot | Yes | Yes | 3 |
| Power posing | Evidence-first | Yes | Yes | 5 |
| Mozart effect | Zero-shot | Yes | Yes | 4 |
| Mozart effect | Evidence-first | No | Yes | 4 |
| Minimum wage | Zero-shot | No | Yes | 3 |
| Minimum wage | Evidence-first | Yes | Yes | 5 |

Evidence-first prompting produced the stronger overall explanations and correctly identified the methodological nature of the minimum-wage disagreement. One failure occurred in the zero-shot power-posing answer: it stated that the replication found no effect on *any* measured outcome, overlooking the significant self-reported feeling-of-power result. Another useful failure occurred for minimum wage: the zero-shot answer described opposing employment estimates but labelled the conflict only as `contradictory_results`, missing that the studies used different data sources and samples. Evidence-first prompting also misclassified the Mozart pair as `replication_failure`; the explanation was accurate, but the selected gold-label category for this pair is `contradictory_results`. This illustrates that category boundaries can be ambiguous even when the underlying disagreement is correctly described.

## Can abstracts alone identify a scientific conflict?

Abstracts are often sufficient to detect a possible disagreement and identify the broad claim being disputed. They are less reliable for explaining *why* the findings differ. Important missing details can include sample size and composition, operational definitions, exact outcome measures, statistical significance and effect sizes, control conditions, data sources, and analytical choices. For example, an abstract-level comparison of the minimum-wage papers can show opposite employment estimates, but the methodological explanation requires checking that one study used telephone surveys and the other used payroll records and a different restaurant sample. Similarly, the power-posing papers agree on self-reported feelings of power while disagreeing on physiological and behavioral outcomes. Therefore, abstract-only prompting is useful for initial conflict detection, but full-text evidence is needed to validate the category and explain the disagreement precisely.

## Tools

ChatGPT (GPT-6) was used to help identify and compare the paper pairs, draft the reference labels, run the two prompting strategies, and prepare the report and code. The included Python script allows both strategies to be rerun with an OpenAI-compatible model; new outputs may vary by model/version.
