import os, html
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, PageBreak, CondPageBreak, KeepTogether, Table, TableStyle
from publication_theme import MyDocTemplate, Cover, MathImage, VennDiagram, TreeDiagram, H, grid, callout, toc, styles, NAVY, TEAL, MINT, PALE, GREY, INK, LIGHT, WHITE
from lesson_bank import LESSONS

OUT='deliverables/MYP5_Mathematics_Complete_Teacher_Teaching_Resource.pdf'
os.makedirs('deliverables',exist_ok=True)
def plain(s,style='BodyX'): return Paragraph(html.escape(s).replace('\\n','<br/>'),styles[style])
def math(expr,fs=13): return MathImage(expr,fontsize=fs)
def bullet(s): return Paragraph('•&nbsp; '+html.escape(s),styles['BulletX'])
styles.add(ParagraphStyle(name='AnswerX',parent=styles['BodyX'],fontSize=8.2,leading=10.2,spaceAfter=3))
styles.add(ParagraphStyle(name='AnswerBulletX',parent=styles['AnswerX'],leftIndent=13,firstLineIndent=-8,bulletIndent=0))
def answer(s): return Paragraph(html.escape(s).replace('\\n','<br/>'),styles['AnswerX'])
def answer_bullet(s): return Paragraph('•&nbsp; '+html.escape(s),styles['AnswerBulletX'])

# Ready-to-administer weekly instruments and the source-plan Component 2 task.
LESSONS[3]['weekly_assessment']={
 'title':'Week 1 probability and data check (15 marks; 20 minutes)','instructions':'Work independently. Show event sets, working and a brief interpretation. Use only a calculator if permitted by school policy. Criteria A(i–iii), B(ii), C(i,iv).',
 'questions':['1. A fair six-sided die is rolled. Write S, then find P(prime) and P(not prime). [3]','2. Two fair dice are rolled. Find P(sum=7) using ordered outcomes and explain why totals are not equally likely. [4]','3. If P(A)=0.28, find P(A′) and name the rule. [2]','4. In 50 spins, red appears 23 times. Calculate relative frequency and compare with theoretical P(red)=0.5. [3]','5. A learner says that after five tails, heads is due. Correct the claim using probability language. [3]'],
 'answers':['1. S={1,2,3,4,5,6}; primes {2,3,5}, P=3/6=1/2; not prime {1,4,6}, P=3/6=1/2.','2. Six ordered pairs sum to 7 out of 36, so P=6/36=1/6. The 11 totals occur in unequal numbers of ordered pairs.','3. P(A′)=1−.28=.72, complement rule.','4. 23/50=.46=46%; this is .04 below theory and is a finite-run estimate.','5. For independent fair tosses, the probability of heads next remains 1/2; prior tails do not change it.'],
 'marking':['Q1: sample space 1; correct prime probability 1; complement-set probability 1.','Q2: 36 outcomes 1; six favourable pairs 1; 1/6 1; explanation of unequal totals 1.','Q3: complement rule 1; .72 1.','Q4: relative frequency .46 1; comparison .04 below 1; finite-sample interpretation 1.','Q5: independence 1; probability remains 1/2 1; “not due” explanation 1.']}
LESSONS[7]['weekly_assessment']={
 'title':'Week 2 probability systems quiz (15 marks; 15 minutes)','instructions':'Individual quiz, calculator permitted. Focus: selecting and applying the correct rule in familiar problems. Criteria A(i–iii); mathematical communication is observed formatively.',
 'questions':['1. P(A)=0.60, P(B)=0.35, P(A∩B)=0.20. Calculate P(A∪B). [2]','2. Can two positive-probability events be mutually exclusive and independent? State why. [2]','3. Two cards are drawn from a 52-card deck. Find P(both hearts) (a) with replacement; (b) without replacement. [3]','4. Of 200 walkers, 150 arrive on time. Find P(on time|walk). [2]','5. A fair coin and fair die are used. Find P(tails and a number greater than 4). [2]','6. Explain why P(A|B) and P(B|A) need not be equal. [4]'],
 'answers':['1. .60+.35−.20=.75.','2. No. Mutually exclusive gives intersection 0; independence requires P(A)P(B)>0.','3. With replacement: (13/52)^2=1/16. Without: (13/52)(12/51)=1/17.','4. 150/200=.75.','5. (1/2)(2/6)=1/6.','6. P(A|B)=P(A∩B)/P(B); P(B|A)=P(A∩B)/P(A), so denominators are different conditioned groups.'],
 'marking':['Q1 correct rule 1, result 1.','Q2 no 1, intersection/product contradiction 1.','Q3 with replacement 1, without replacement 1, updated probability rationale/result 1.','Q4 correct denominator and result 2.','Q5 independent product and result 2.','Q6 correct first definition 1; second definition 1; different denominators 1; contextual explanation 1.']}
LESSONS[8]['weekly_assessment']={
 'title':'Week 3 risk and expected-value formative check (12 marks; 15 minutes)','instructions':'Complete individually. Context figures are illustrative teaching data, not medical advice. Criteria A(i–iii), C(i,iv), D(i,ii,v).',
 'questions':['1. Pay €1; receive €2 gross if a fair die shows six, otherwise nothing. Find net outcomes and expected net value. [4]','2. Prevalence=1%, sensitivity=95%, specificity=95%. In 1,000 people, estimate P(condition|positive). [5]','3. Give two limitations of using expected value to predict one play. [2]','4. State the difference between absolute and relative risk if an event changes from 1 in 10,000 to 2 in 10,000. [1]'],
 'answers':['1. Net +€1 on six, −€1 otherwise; E=(1)(1/6)+(−1)(5/6)=−2/3 euro.','2. Expected affected=10; TP=9.5. Unaffected=990; FP=49.5. Positive=59. P(condition|positive)=9.5/59≈.161=16.1%.','3. Long-run mean is not a one-play prediction; outcomes vary; assumptions may fail. Any two.','4. Absolute increase=1/10,000; relative risk increases by 100% (doubles).'] ,
 'marking':['Q1 net outcomes 2; weighted sum and result 2.','Q2 counts 2; denominator positive total 1; ratio/percent 1; interpretation or expected-count note 1.','Q3 one mark each for two valid limitations.','Q4 absolute and relative distinction 1.']}
LESSONS[10]['weekly_assessment']={
 'title':'Week 3 Component 2 — The Fair Game Investigation (summative; Criteria B, C, D)','instructions':'Submit a 600–900 word report plus diagrams, calculations, dated investigation journal and raw trial record. At least 100 trials are required; pooled trials may be agreed. Optional 3-minute fairness briefing. No wagering or spending is required; the game is analysed mathematically.',
 'questions':['Commission: You are the mathematical consultant to a school fair or community fundraiser. Decide whether a game gives players a fair chance or the organiser an expected advantage, and recommend a mathematically justified improvement.','Your report must: (1) define the question and context; (2) state rules and assumptions; (3) construct a complete sample space or probability model; (4) calculate event probabilities and expected net value; (5) report at least 100 simulation trials and compare relative frequencies with theory; (6) state a general rule and verify/justify it; (7) make a recommendation and evaluate limitations; (8) cite sources and declare help.'],
 'answers':['There is no single numerical answer: assess the student’s selected game against the task criteria. A strong report has a reproducible model, correct calculations, genuine raw trial data, a justified generalisation, coherent notation, and a recommendation whose assumptions and limitations are explicit.'],
 'marking':['Criterion B (8): 7–8 precise general rule consistent with findings, verified and justified, limits addressed; 5–6 accurate rule and verification with partial justification; 3–4 supported rule with limited verification; 1–2 tentative prediction with substantial support; 0 no descriptor met.','Criterion C (8): 7–8 consistent notation and complete, coherent, concise reasoning; 5–6 generally coherent with a gap; 3–4 partial notation/argument; 1–2 fragmented/asserted reasoning; 0 no descriptor met.','Criterion D (8): 7–8 relevant elements identified, strategy applied, conclusion justified in context with assumptions/limits; 5–6 sound model and reasonable context comment; 3–4 adequate but superficial; 1–2 limited application; 0 no descriptor met.','Use the applicable official Year 5 descriptors as authoritative. Do not convert raw marks to criterion levels mechanically.']}
LESSONS[11]['weekly_assessment']={
 'title':'Week 3 submission and communication assessment — inquiry reflection','instructions':'The report and journal are submitted at the start of the period. Complete the student-facing reflection and, if selected, deliver a 3-minute briefing. The report is the summative Component 2 evidence; the reflection is formative.',
 'questions':['1. Give your recommendation in one sentence and identify the calculation that supports it.','2. Name one assumption and one limitation.','3. Respond to one factual, conceptual or debatable inquiry question with a unit example.'],
 'answers':['Teacher marks the submitted report with the B/C/D rubric in Lesson 11. Reflection answers are student-specific; record actual evidence, not predicted achievement.'],
 'marking':['Reflection: 1 point for mathematically specific recommendation, 1 for relevant evidence, 1 for an assumption/limitation; use as formative evidence, not as a substitute for the investigation criterion judgement.']}

# ---------------- publication construction ----------------

def add_unit_analysis(story):
    story.append(PageBreak()); story.append(H('UNIT PLAN ANALYSIS & TEACHING MAP',1,'unit-map'))
    story.append(plain('Primary curriculum source: the supplied 37-page Oak International School MYP 5 Mathematics Unit Planner, Unit 2 — Chance & Certainty: Probability. This resource develops that unit only; it is not a generic MYP5 textbook or a full-year curriculum.'))
    rows=[
      ['Unit / term / time','Unit 2 — Chance & Certainty: Probability; Term 1; 3 weeks; approximately 12 periods / 9 hours. Assumption: 4 periods per week, 45 minutes each; confirm against timetable.'],
      ['Key concept / related concepts','Logic / Systems and Justification.'],
      ['Global context','Identities and relationships; exploration: personal efficacy and agency, attitudes, motivations, independence, happiness and the good life.'],
      ['Statement of inquiry','Logic applied to systems, through justification, develops personal efficacy and agency that shape attitudes, motivations and independent decisions about identity, relationships and well-being.'],
      ['Topics in approved sequence','Simple probability; probability systems; conditional probability. Developed sequence: sample spaces and equally likely outcomes; complement and simulation; union/intersection and addition rule; independence and multiplication; trees and tables; conditional probability and base rates; expected value, fairness, risk literacy and investigation.'],
      ['Assessed criteria / strands','A(i,ii,iii); B(ii,iii); C(i,iv); D(i,ii,v). Levels are determined holistically using current official/school-approved descriptors, not by raw percentage conversion.'],
      ['ATL focus','Thinking—critical thinking; Social—collaboration; Communication. Supporting practice: research/information literacy, self-management, affective persistence and reflection for the investigation.'],
      ['Service as action','Analyse fairness of school/community games or lotteries and propose improvements; offer risk-literacy workshops. Gambling is a mathematical object of analysis, not an endorsement or required wager.'],
      ['Assessment architecture','P4 simulation and Week 1 check; P7 independence claim-evidence-justification and launch; P8 15-minute A quiz; P9 EV/risk check; P10 Component 1 A check; P11 investigation workshop; P12 report, briefing and reflection.'],
      ['Confirm locally','Academic year/dates, period timetable, equipment/platform, textbook, inclusion accommodations, academic-honesty/AI policy, assessment calendar/weighting, teacher-of-record fields and whether EV is within agreed MYP5 sequence. No student outcomes are supplied or invented.']]
    story.append(grid(['Planner element','Unit 2 specification'],rows,[42*mm,132*mm]))
    story.append(H('Week-by-week and period map',2))
    maprows=[
      ['Week 1 · P1–P4','Engage/diagnose; sample spaces and ordered outcomes; simple probability and complement; simulation/relative frequency.','A(i–iii), B(ii), C(i).'],
      ['Week 2 · P5–P8','Overlap and event systems; addition rule; independence/multiplication and replacement; conditional probability/base-rate table; launch investigation.','A(i–iii), B(ii,iii), C(i,iv), D(i,ii).'],
      ['Week 3 · P9–P12','Expected value/fairness/risk; Component 1; investigation conference and report; briefing/submission/reflection.','A(i–iii); B(ii,iii); C(i,iv); D(i,ii,v).']]
    story.append(grid(['Week / periods','Actual curriculum progression','Criteria'],maprows,[36*mm,98*mm,40*mm]))
    story.append(H('Inquiry questions from the planner',2))
    for s in [
      'Factual: How is conditional probability calculated? Additional factual questions: What is a sample space and how is a simple event probability determined? What rules connect combined events?',
      'Conceptual: How does logical justification of systems build personal agency? Additional conceptual questions: How does theoretical versus experimental probability shape justified claims? Why can P(A|B) differ from P(B|A)?',
      'Debatable: Should probabilistic reasoning determine attitudes toward personal identity and relationships? Additional debate: Should game fairness be judged by expected value rather than individual experience? Is mathematical reasoning or human judgement more reliable for everyday risk?'
    ]: story.append(bullet(s))
    # The source planner's assessment and screening ambiguities are explained in Lessons P8–P10.


from math_maps import BOARD_MATH, EXAMPLE_MATH

def render_lesson(story,L):
    n=L['n']; anchor=f'lesson-{n:02d}'
    if n==1: story.append(PageBreak())
    else: story.append(CondPageBreak(330))
    # PART A is kept intact with its lesson title so no lesson begins with a split information table.
    lesson_heading=H(f"WEEK {L['week']}  ·  LESSON {n:02d} — {L['title']}",1,anchor)
    part_a_heading=H('PART A — LESSON INFORMATION',2)
    info=[['Week / lesson',f"Week {L['week']} · Lesson P{n} of 12 · assumed 45-minute period"],['Topic / subtopic',L['topic']+' — '+L['sub']],['Learning objectives','<br/>'.join('• '+html.escape(x) for x in L['objectives'])],['Prior knowledge',html.escape(L['prior'])],['Key mathematical vocabulary',html.escape(L['vocab'])],['Relevant MYP criteria',html.escape(L['criteria'])],['Expected student outcomes',html.escape(L['outcomes'])]]
    story.append(KeepTogether([lesson_heading,part_a_heading,grid(['Information','Lesson specification'],info,[40*mm,134*mm])]))
    # PART B
    story.append(H('PART B — COMPLETE TEACHER EXPLANATION (TEACHER ONLY)',2))
    story.append(plain('Deliver the following mathematical explanation in sequence; use the worked models and checks rather than relying on a topic summary.'))
    for i,p in enumerate(L['teacher'],1): story.append(plain(f'{i}. {p}'))
    story.append(callout('Board / teaching sequence','Use the sequence in Part C as the student-facing record. Elicit an answer before modelling; require students to identify the event and the reference group before selecting a rule.'))
    # PART C
    story.append(H('PART C — EXACT BOARD NOTES FOR STUDENTS (STUDENT-FACING)',2))
    for label,content in L['board']:
        story.append(H(label,3))
        math_labels={'Rule','Rules','Counting rule','Venn count','General rule','Mutually exclusive case','Complement strategy','Formula','Test and rule','Product test','With replacement','Without replacement','Representations'}
        if isinstance(content,str) and (content.startswith('\\') or label in math_labels):
            story.append(math(content,13))
        else: story.append(plain(content))
        if label=='Example' and BOARD_MATH.get(n): story.append(math(BOARD_MATH[n][0],12))
    if n==2:
        dice=grid(['Die 1 \\ Die 2','1','2','3','4','5','6'],[[str(i)]+[str(i+j) for j in range(1,7)] for i in range(1,7)],[27*mm]+[24.5*mm]*6)
        for i in range(1,7): dice.setStyle(TableStyle([('BACKGROUND',(7-i,i),(7-i,i),MINT)]))
        story.append(plain('Board diagram: each cell is an equally likely ordered pair; tinted cells sum to 7.'))
        story.append(dice)
    if n==5:
        story.append(plain('Board diagram: label A-only, A∩B and B-only; the union is all three regions.'))
        story.append(VennDiagram())
    if n==7:
        story.append(plain('Board diagram: two draws with replacement; multiply the branch probabilities along each path.'))
        story.append(TreeDiagram())
    if n==8:
        story.append(plain('Illustrative 1,000-person screening table: prevalence 1%, sensitivity 95%, specificity 95%. These are expected counts.'))
        story.append(grid(['','Positive','Negative','Total'],[['Condition present','9.5','0.5','10'],['Condition absent','49.5','940.5','990'],['Total','59','941','1,000']],[42*mm,38*mm,38*mm,38*mm]))
    # PART D
    story.append(H('PART D — ADDITIONAL WORKED EXAMPLES (STUDENT-FACING)',2))
    for ex_index,(level,q,work,reason) in enumerate(L['examples']):
        story.append(H(f'{level} worked example',3)); story.append(plain('Question. '+q)); story.append(plain('Method, intermediate working and result. '+work))
        if ex_index < len(EXAMPLE_MATH.get(n,[])): story.append(math(EXAMPLE_MATH[n][ex_index],12))
        story.append(plain('Reasoning check. '+reason))
    # PART E
    story.append(H('PART E — CLASSWORK EXERCISES (STUDENT-FACING)',2))
    story.append(plain('Show working. Define events where useful. Give exact fractions unless a decimal or percentage is requested. Teacher solutions are in the Teacher-Only Answer Bank.'))
    for section,qs in L['exercises']:
        story.append(H(section,3))
        for q in qs: story.append(plain(q))
    # PART F
    story.append(H('PART F — FORMATIVE ASSESSMENT (STUDENT-FACING)',2))
    story.append(plain('Lesson exit check — complete independently in the final minutes. Answers and marking cues are kept in the Teacher-Only Answer Bank.'))
    for q in L['formative']: story.append(plain(q))
    from weekly_assessments import WEEKLY_ASSESSMENTS
    if n in WEEKLY_ASSESSMENTS:
        WA=WEEKLY_ASSESSMENTS[n]; story.append(H(WA['title'],3)); story.append(plain('Instructions. '+WA['instructions']))
        for q in WA['questions']: story.append(plain(q))
        story.append(plain('Teacher criterion marking guidance is provided in the answer bank; use the task criteria and official descriptors as authoritative.'))
    from weekly_assessments import COMPONENT_A_CHECK
    if n==10:
        WA=COMPONENT_A_CHECK; story.append(H(WA['title'],3)); story.append(plain('Instructions. '+WA['instructions']))
        for q in WA['questions']: story.append(plain(q))
        story.append(plain('Teacher key and marking guidance are in the Teacher-Only Answer Bank.'))
    if n in (9,11,12) and 'weekly_assessment' in L:
        WA=L['weekly_assessment']; story.append(H(WA['title'],3)); story.append(plain('Instructions. '+WA['instructions']))
        for q in WA['questions']: story.append(plain(q))
        story.append(plain('Teacher key and marking guidance are in the Teacher-Only Answer Bank.'))
    if n==7:
        story.append(H('Fair Game Investigation — launch brief',3))
        story.append(plain('Choose a simple, safe, no-wager game (or propose a spinner/dice/coin model). In your journal, write the research question, exact rules, what counts as a win, and a complete outcome space. Predict the theoretical probability and expected net value if a notional entry/prize is used. Identify assumptions and a fair comparison. In P11 you will collect or simulate at least 100 trials, compare data with theory, justify a general rule, and recommend whether/how to change the game. Keep raw results; do not invent observations.'))
    # PART G
    story.append(H('PART G — HOMEWORK (STUDENT-FACING)',2))
    story.append(plain('Complete in your exercise book. Include enough working for another reader to follow your reasoning.'))
    for q in L['homework']: story.append(plain(q))
    # PART H
    story.append(H('PART H — DIFFERENTIATION (TEACHER ONLY)',2))
    for label,txt in L['differentiation']:
        story.append(H(label,3)); story.append(plain(txt))
    story.append(plain('Apply the learner’s inclusion plan and school accommodations. Flexible grouping is based on current evidence, not fixed labels.'))
    # PART I
    story.append(H('PART I — MYP eASSESSMENT CONNECTION (TEACHER ONLY / STUDENT PROMPT)',2))
    q,a=L['eassess']; story.append(plain('Original practice prompt (not an official IB item). '+q)); story.append(plain('Teacher answer / evidence to look for. '+a))
    story.append(plain('Connection. Identify the item’s criterion evidence from the prompt label; require a model choice, visible reasoning, and a contextual conclusion where appropriate. Use timed conditions progressively, not at the expense of conceptual teaching.'))


def render_answer_bank(story):
    story.append(PageBreak()); story.append(H('TEACHER-ONLY ANSWER BANK & MARKING GUIDANCE',1,'answer-bank'))
    story.append(callout('Do not distribute with student papers','This section contains answers, assessment keys, and task-specific marking guidance. Use actual student work and recorded class data; no outcomes are pre-filled.'))
    from weekly_assessments import WEEKLY_ASSESSMENTS, COMPONENT_A_CHECK
    for lesson_index,L in enumerate(LESSONS):
        if lesson_index>0: story.append(PageBreak())
        story.append(H(f"P{L['n']} ANSWERS — {L['title']}",1))
        story.append(H('Classwork solutions',2))
        answer_index=0
        for section,qs in L['exercises']:
            story.append(H(section,3))
            for line in L['exercise_answers'][answer_index:answer_index+len(qs)]: story.append(answer(line))
            answer_index+=len(qs)
        story.append(H('Lesson formative exit-check key',2))
        for line in L['formative_answers']: story.append(answer(line))
        if L['n'] in WEEKLY_ASSESSMENTS:
            WA=WEEKLY_ASSESSMENTS[L['n']]; story.append(H('Weekly assessment answer key and marking scheme',2)); story.append(answer(WA['title']))
            for a in WA['answers']: story.append(answer(a))
            for m in WA['marking']: story.append(answer_bullet(m))
        if L['n']==10:
            WA=COMPONENT_A_CHECK; story.append(H('Criterion A timed practice — answer key and mark scheme',2)); story.append(answer(WA['title']))
            for a in WA['answers']: story.append(answer(a))
            for m in WA['marking']: story.append(answer_bullet(m))
        if L['n'] in (9,11,12) and 'weekly_assessment' in L:
            WA=L['weekly_assessment']; story.append(H(WA['title']+' — key / teacher guidance',2))
            for a in WA['answers']: story.append(answer(a))
            for m in WA.get('marking',[]): story.append(answer_bullet(m))
        story.append(H('Homework complete solutions',2))
        for line in L['home_answers']: story.append(answer(line))
    story.append(PageBreak()); story.append(H('Fair Game Investigation — teacher model and standard',1,'investigation-model'))
    story.append(answer('Illustrative teacher model only; students must submit their own chosen game and raw trial evidence.'))
    story.append(H('Worked model: €1 entry; gross €3 on a six',2))
    story.append(answer('Define net player gain X. On a six, X=€2 with probability 1/6; otherwise X=−€1 with probability 5/6.'))
    story.append(math(r'E(X)=2\left(\frac{1}{6}\right)-1\left(\frac{5}{6}\right)=-\frac{1}{2}\text{ euro per play}',14))
    story.append(answer('Theoretical win probability is 1/6. For an illustrative 120-trial dataset with 21 wins, relative frequency=21/120=0.175; net total=21(2)+99(−1)=−57 euros; mean net return=−57/120=−€0.475, close to but not equal to the theoretical −€0.50. This dataset is explicitly illustrative, not classroom evidence.'))
    story.append(answer('A zero-EV player game with the same one-in-six win and €1 entry requires net win €5, hence gross payout €6: (1/6)(5)+(5/6)(−1)=0. A recommendation must still state assumptions, non-monetary costs and finite-simulation limitations.'))
    story.append(H('Worked exemplar report (illustrative model)',2))
    for paragraph in [
      'Question and context. The committee proposes a game with a €1 entry fee. A fair six-sided die is rolled once; a player receives €3 gross if the result is six and receives no prize otherwise. The question is whether this is fair to the player under an expected-net-value definition and whether the committee should alter the payout.',
      'Model. The sample space is S={1,2,3,4,5,6}, with each face equally likely. Let W be a win. P(W)=1/6 and P(W′)=5/6. After the €1 stake, the net outcomes are +€2 on a six and −€1 on any other face. The probabilities total 1, so the model is exhaustive.',
      'Expected value. E(X)=(1/6)(€2)+(5/6)(−€1)=−€0.50 per play. The player has a negative expected net return and the organiser an expected advantage of €0.50 per play, assuming the die is fair, the rules remain fixed and no other costs apply. This is a long-run average, not a prediction that every player loses.',
      'Illustrative evidence. In a teacher-created example of 120 simulated trials, 21 wins occur. The relative frequency is 21/120=0.175, compared with theoretical 1/6≈0.167. The observed total net is 21(€2)+99(−€1)=−€57; mean net is −€57/120=−€0.475. This sample is close to, but not equal to, the theoretical expectation. These figures are illustrative and must never be presented as a class’s actual results.',
      'Justification and recommendation. The model’s expected value is the weighted mean of the exhaustive net outcomes; repeating the same independent trial supports interpreting this as a long-run average. The simulation is consistent with, but does not prove, the theoretical model. To make the player’s expected net value zero while keeping the €1 fee and one-in-six win, set the gross prize to €6: net +€5 on a six and −€1 otherwise, giving (1/6)(€5)+(5/6)(−€1)=0. The committee should disclose odds and costs clearly. Limitations include finite trial variation, whether the physical die is truly fair, and non-monetary factors not represented by expected value.'
    ]: story.append(answer(paragraph))
    story.append(H('Report completion checklist',2))
    for s in ['Research question and context identified.','Rules, sample space, event definitions and assumptions are explicit.','All probabilities sum to 1; expected net value includes the stake.','At least 100 genuine trials are recorded and relative frequencies are compared with theory.','General rule is stated and justified; simulation is not presented as proof.','Recommendation is linked to mathematics; limitations and source/help declaration are included.']: story.append(answer_bullet(s))


def build():
    items=[('Unit Plan analysis & mapping','unit-map')]+[(f"Week {L['week']} · Lesson P{L['n']} — {L['title']}",f"lesson-{L['n']:02d}") for L in LESSONS]+[('Teacher-only answer bank','answer-bank'),('Fair Game Investigation model','investigation-model')]
    doc=MyDocTemplate(OUT,'COMPLETE TEACHER RESOURCE')
    story=[Cover('MYP 5 Mathematics','Complete Teaching Resource · Unit 2 Probability','Ready-to-Teach Teacher Resource'),PageBreak(),H('CONTENTS',1),toc(items),Spacer(1,8),callout('How this resource is organised','Each of the twelve 45-minute lessons follows the requested sequence A–I. Student-facing board notes, worked examples, classwork, weekly papers and homework are explicitly separated from teacher-only explanations, differentiation and answer keys. Practice items are original and are not official IB questions.')]
    add_unit_analysis(story)
    for L in LESSONS: render_lesson(story,L)
    render_answer_bank(story)
    doc.build(story)
    print('Created',OUT)

if __name__=='__main__': build()
