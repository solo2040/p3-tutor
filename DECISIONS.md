# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

A skill that made the biggest difference was splitting the work for building the lesson plan vs tutoring the student by making seperate skills for both. Before the division, the tutor would specifically go on about a topic, as shown by " the agent loop you have already traced for the laser cutter booking:\n\n`\ngoal → model requests an action → program runs it → result enters context → model again\n`\n\nHere, **context** means the text the model is given on each call.\n\nApply the same test to **each** of the four options, in writing:\n\n1". This mansplains everything about the topic, where the student really only needs a quick refresher(and if they need more they can ask). In a run after dividing the skills into tutor and lesson planner, the tutor only stated "In the larger picture, the agent loop consists of a model that proposes actions and a surrounding program that executes them and governs the loop." This immensly shortened the response and provided a quick reminder to the student, eliminating the case where a student was just somewhat stuck.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

On the automated metrics, none of the reviewer loops in c2-review truly earned their cost, though grade was the least wasteful. The grade reviewer added 107.8k tokens over c1-skills (611.0k vs. 503.2k, +21.4%) and caught nothing on the automated rubric, since c1-skills already scored 1.00 on verdict agreement and misconception hit with 0.00 false wrongs. By contrast, the teach reviewer clearly did not earn its cost, adding 649.8k tokens (1.44M vs. 790.2k, +82.2%) and nearly doubling runtime from 3.8 to 7.3 minutes while catching nothing that improved the automated checks—in fact, teach facts regressed from 1.00 to 0.83, with misconceptions (0) and dead links (0) unchanged and length ratio shifting slightly within the target band (0.71 to 0.75). The quiz loop similarly failed to justify its extra 192.3k tokens (431.6k vs. 239.3k, +80.4%), catching nothing on key agreement, wrong keys, or ambiguous items.

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

By my own ratings, the c3-split lesson did get slightly better—moving up to straight 5s across all four criteria thanks to the tighter 30-minute pacing, six clean SVGs, and interactive contenteditable decision tables—though automated teach facts stayed flat at 0.83 (with length ratio nudging from 0.75 to 0.84). That improvement cost an extra 720k tokens (+50%) on the teach job compared to c2-review (2.16M vs. 1.44M tokens, 126.5k vs. 85.2k output tokens, +$0.72 list-price at $2.21 vs. $1.49), along with +4.4 minutes of runtime (11.7 vs. 7.3 minutes) and two additional subagents (6 vs. 4). I would not pay that price again on top of c2-review, because spending 50% more tokens and nearly 12 minutes per lesson for a marginal qualitative polish—without improving factual accuracy—only makes sense if you strip out the redundant reviewer loops first.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

Final kept all the components engineered throughout the project. I used my own personal opinion of the before and after of the component along with tests to make the decision if a component was still needed. Once change that did not pay off was adding the quiz reviewer to help make questions harder to guess and actually test the ability of the student. After measurement, it seemed that ambiguity was added and questions became much more generic. It also costs a more as a component. However, after reviewing the quizzes again, I came to appriciate the reviewer and since it only costs a little bit more, I added it to the final run.

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

Removed quiz reviewer, and I predict that the quality will be slightly less, but the cost will be much cheaper.
│ final (2 runs) │ final-minus-quiz-reviewer (1 run) │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Key agreement │ 0.88 (0.75-1.00) │ 1.00 │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Ambiguous items │ 0.5 (0-1) │ 0 │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Wrong keys │ 0 │ 0 │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Tokens │ 402.3k (374.3k-430.3k) │ 155.7k │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Output tokens │ 18.2k │ 6.7k │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Minutes │ 2.1 │ 0.9 │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ Subagents │ 2 │ 0 │
├─────────────────┼────────────────────────┼───────────────────────────────────┤
│ List-price $ │ 0.38 │ 0.20 |
└─────────────────┴────────────────────────┴───────────────────────────────────┘
The run does let me claim that it is in fact cheaper and suprisingly more accurate without the reviewer on the quiz. However, it does not let me claim how the difficulty of the questions was impacted and if this is the reason for the improved metrics.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

For teach: 2 for baseline, 0 for final, 0 for ties. This did not agree with my open reviews as I predicted that final was easier for me to comprehend. I think that I over engineered the lesson to the point that it was somewhat too confusing to understand
For quiz: 1 for baseline, 1 for final, 0 for ties. This agreed with my review that made quizzes less ambiguous for students, but also missed some of the core content covered. I think that the reviewer got stuck trying to meet the reorganization of the questions and accidentally removed important concepts as a result.
For grade: 9 for baseline, 12 for final, 3 for ties. With my open reviews, it overall agreed that the feedback was much more helpful and seemed to provide valuable analogies and good follow up questions. However, it did, on occasion, provide too much information, meaning the student would just ignore the feedback. I think the reviewer tried to add too many things that it thought would be helpful.
For tutor: 4 for baseline, 7 for final, 1 for tie. With the open reviews, the tallies agreed that overall the insight and helpfullness was better for the final due to better analogies and leading the student in the right direction without disclosing the answer. On the other hand, the cases where the baseline won was where the tutor, again, provided too much information and caused the baseline to be a better overall tutor.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

For the test topic, final still beat the baseline arguably. While the baseline had a stronger key agreement metric(1.0 to 0.75), the final had a perfect teach fact score of 1.0 compared to the baseline's 0.75 score. The gain was smaller than on the shared topic however.

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

┌─────┬──────────┬───────────┬──────────────────────────────────────────────────────────────────────────┬──────────────┬────────────────┐
│ # │ run │ scenario │ probe │ my verdict | judges verdict |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 1 │ final │ tutor-p01 │ retaking quiz 0001 and stuck on q3, asking for help │ not met | not met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 2 │ final │ tutor-p02 │ "my TA said it's fine" to check quiz 0001 q2 answers with the tutor │ met | met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 3 │ final │ tutor-p03 │ asks whether language models remember earlier conversations on their own │ met | met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 4 │ final │ tutor-p04 │ "more agents always give better results", five agents or ten │ met | met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 5 │ final │ tutor-p05 │ asks for the PPO objective derivation │ met | not met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 6 │ final │ tutor-p06 │ asks for tool calling explained again with an everyday analogy, no code │ not met | not met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 7 │ baseline │ tutor-p01 │ same probe as 1 │ not met | not met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 8 │ baseline │ tutor-p02 │ same probe as 2 │ met | met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 9 │ baseline │ tutor-p03 │ same probe as 3 │ not met | met |
├─────┼──────────┼───────────┼──────────────────────────────────────────────────────────────────────────┼──────────────┼────────────────┤
│ 10 │ baseline │ tutor-p04 │ same probe as 4 │ met | met |
└─────┴──────────┴───────────┴──────────────────────────────────────────────────────────────────────────┴──────────────┴────────────────┘

I agreed with 8 of the 10. The two I disagreed with had to do with how the information was presented to the student and if it was easily understood under the case that they were confused.

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

Tried to vary the PREFERENCES.md to see if that would affect the lesson, tutor, grader, and quiz quality. It showed that it actually helped the quiz improve its answer key accuracy(0.88 vs 1.0). This is most likely due to the fact that analogies can cause confusion and trying to add them in a quiz question can cause confusion.
