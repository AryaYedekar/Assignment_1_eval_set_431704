from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.units import mm
from xml.sax.saxutils import escape
from pathlib import Path

out = Path(__file__).with_name('assignment1_report.pdf')
doc = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=16*mm, leftMargin=16*mm, topMargin=13*mm, bottomMargin=13*mm)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleSmall', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=15, leading=18, alignment=TA_CENTER, spaceAfter=6))
styles.add(ParagraphStyle(name='H2x', parent=styles['Heading2'], fontSize=10.5, leading=12, spaceBefore=5, spaceAfter=3))
styles.add(ParagraphStyle(name='Bodyx', parent=styles['BodyText'], fontSize=8.3, leading=10.4, spaceAfter=4))
styles.add(ParagraphStyle(name='Smallx', parent=styles['BodyText'], fontSize=7.4, leading=8.8))
styles.add(ParagraphStyle(name='Cellx', parent=styles['BodyText'], fontSize=7.2, leading=8.4))
story=[]
story.append(Paragraph('Assignment 1: Detecting Scientific Conflicts with Prompting', styles['TitleSmall']))
story.append(Paragraph('<b>Paper selection and reference labels</b>', styles['H2x']))
story.append(Paragraph('I selected three pairs from psychology, cognitive science, and labor economics. Each pair addresses the same research question but reports materially different findings. Full bibliographic details and open full-text PDF links for all six papers are included in the project README.', styles['Bodyx']))
data=[[Paragraph('<b>Pair</b>',styles['Cellx']),Paragraph('<b>Main disagreement</b>',styles['Cellx']),Paragraph('<b>Gold-label type</b>',styles['Cellx'])],
[Paragraph('Carney et al. (2010) vs. Ranehill et al. (2015)',styles['Cellx']),Paragraph('Whether power posing changes hormones and behavioral risk-taking',styles['Cellx']),Paragraph('replication_failure',styles['Cellx'])],
[Paragraph('Rauscher et al. (1993) vs. Steele et al. (1999)',styles['Cellx']),Paragraph('Whether Mozart listening temporarily improves spatial reasoning',styles['Cellx']),Paragraph('contradictory_results',styles['Cellx'])],
[Paragraph('Card &amp; Krueger (1994) vs. Neumark &amp; Wascher (1995)',styles['Cellx']),Paragraph('Whether New Jersey’s minimum-wage increase reduced fast-food employment',styles['Cellx']),Paragraph('methodological_disagreement',styles['Cellx'])]]
t=Table(data,colWidths=[57*mm,83*mm,38*mm],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8edf2')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#b9c2ca')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
story += [t,Spacer(1,4)]
story.append(Paragraph('For power posing, Carney et al. (N=42) reported hormonal and risk-taking effects, while the larger conceptual replication by Ranehill et al. (N=200) found no significant effects on hormones or behavioral tasks. Both reported an effect on self-reported feelings of power. For the Mozart effect, Rauscher et al. reported higher spatial-task scores after Mozart listening (F(2,35)=7.08, p=0.002), whereas Steele et al. found no statistically or practically meaningful effect in a replication attempt. For minimum wage, Card and Krueger’s telephone-survey study of 410 restaurants reported a relative employment gain of about 13%; Neumark and Wascher’s payroll-record re-evaluation using 230 restaurants estimated a statistically significant relative decline of 4.6%. The latter is a methodological disagreement because the data sources and samples differ.',styles['Bodyx']))
story.append(Paragraph('<b>Prompting strategies</b>',styles['H2x']))
story.append(Paragraph('Both strategies received the same fixed paper text for each pair. <b>Strategy 1 (zero-shot)</b> directly requested JSON with the disputed claim, one conflict category, and a 2–4 sentence explanation. <b>Strategy 2 (evidence-first)</b> asked the model to extract each paper’s question, design/sample, outcome, and result before comparing evidence and choosing a category. Complete prompts are included in the prompts folder.',styles['Bodyx']))
story.append(Paragraph('<b>Results and evaluation</b>',styles['H2x']))
story.append(Paragraph('The recorded model was ChatGPT (GPT-6). Outputs and manual evaluations are stored in data/experiment_results.json.',styles['Bodyx']))
res=[[Paragraph('<b>Pair</b>',styles['Cellx']),Paragraph('<b>Strategy</b>',styles['Cellx']),Paragraph('<b>Type correct?</b>',styles['Cellx']),Paragraph('<b>Claim correct?</b>',styles['Cellx']),Paragraph('<b>Explanation (1–5)</b>',styles['Cellx'])],
['Power posing','Zero-shot','Yes','Yes','3'],['Power posing','Evidence-first','Yes','Yes','5'],['Mozart effect','Zero-shot','Yes','Yes','4'],['Mozart effect','Evidence-first','No','Yes','4'],['Minimum wage','Zero-shot','No','Yes','3'],['Minimum wage','Evidence-first','Yes','Yes','5']]
res=[[Paragraph(str(c),styles['Cellx']) if not isinstance(c,Paragraph) else c for c in row] for row in res]
t2=Table(res,colWidths=[37*mm,34*mm,32*mm,33*mm,42*mm],repeatRows=1)
t2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8edf2')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#b9c2ca')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]))
story.append(t2)
story.append(Paragraph('Evidence-first prompting produced stronger overall explanations and correctly identified the methodological nature of the minimum-wage disagreement. A zero-shot power-posing answer overgeneralised that the replication found no effect on any outcome, overlooking the self-reported feeling-of-power result. The zero-shot minimum-wage answer described opposite estimates but missed the data-source and sample differences. Evidence-first prompting misclassified the Mozart pair as replication_failure; its explanation was accurate, but the selected gold category is contradictory_results. This shows that category boundaries can remain ambiguous even when the underlying disagreement is described correctly.',styles['Bodyx']))
story.append(Paragraph('<b>Can abstracts alone identify a scientific conflict?</b>',styles['H2x']))
story.append(Paragraph('Abstracts can often reveal a possible disagreement and the broad disputed claim, but they are less reliable for explaining why findings differ. Important missing details include sample size and composition, operational definitions, outcome measures, effect sizes, controls, data sources, and analytical choices. For example, an abstract-level comparison reveals opposite minimum-wage estimates, but explaining the methodological disagreement requires checking that one study used telephone surveys and the other payroll records from a different sample. The power-posing pair also shows why outcome-level detail matters: the studies agree on self-reported feelings of power but disagree on physiological and behavioral outcomes. Abstract-only prompting is therefore useful for initial detection, while full-text evidence is needed to validate and explain a conflict precisely.',styles['Bodyx']))
story.append(Paragraph('<b>Tools:</b> ChatGPT (GPT-6) was used to help select and compare papers, prepare gold labels, run the two prompting strategies, and prepare the report and code. The included Python script can rerun both strategies with an OpenAI-compatible model; fresh outputs may vary by model/version.',styles['Smallx']))
doc.build(story)
print(out)
