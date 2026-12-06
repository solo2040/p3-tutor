# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261204-033642-agent-architecture-m30-r1, is c1-skills full run

**My thoughts:**

The quiz should get a reviewer first that checks to make sure that an answer cannot be determined based on the first 2-3 words in a mcq. Specifically, in bench/runs/c1-skills/20261204-033642-agent-architecture-m30-r1 run in quiz 0002 for q5, 3 of the 4 answer choices started with "an agent", which meant I was able to eliminate those three and choose a imediatly without reading the rest of the answer since I knew it couldn't be an agent.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: In q5 of quiz 0002, three options began "An agent" and could be ruled out unread, so a quiz reviewer now checks whether each mcq's first few option words give the answer away, along with the quiz criteria, in a loop of at most two reviews.

### Round 2

**Run:** bench/runs/\_live/20261204-052557-agent-architecture-m30-r1, scenarios quiz with reviewer, grading without reviewer

**My thoughts:**

The review definently helped in eliminating vaugeness in questions and an answer standing out based on the first couple of words. However, the extra cost of the generation is significant and, in my opinion, it is not worth the review. From the graders perspective, not every incorrect explaination requires an analogy. If the explaination is simple, then no need for an analogy.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz review helped but cost too much, so the loop now runs one review instead of up to two, and the drafts are written with the Write tool, because a rejected shell command had wasted a reviewer start.

### Round 3

**Run:** bench/runs/\_live/20261205-201515-agent-architecture-m30-r1, scenarios quiz with reviewer

**My thoughts:**

The review costs less and still managed to achieve the solution to the problem that I originally pointed out. For the grader, not every incorrect explaination requires an analogy. If the explaination is simple, then no need for an analogy.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: Not every incorrect explanation needs an analogy, so the grade skill now uses one only when the plain explanation is hard to follow, and a grade reviewer checks that, along with the feedback criteria, in one review.

### Round 4

**Run:** bench/runs/\_live/20261205-212319-agent-architecture-m30-r1, scenarios grader with reviewer

**My thoughts:**

The review did a great job of removing unnessesary analogies but using them when nessesary. For the lesson reviewer, it needs to verify that paragraphs don't introduce too much cognitive load on the reader.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson reviewer needs to verify that paragraphs do not overload the reader, so it checks cognitive load paragraph by paragraph, along with the four lesson criteria, in one review.

## Major review

**Run:** bench/runs/c2-review/20261205-233444-agent-architecture-m30-r1

**Live tries:**

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 4

#### Alignment with the learning goal

Rating: 5

#### Overall quality

Rating: 4

Adding a blank memory-plan decision table at the end of the practice section would definently help

### Quiz

#### Difficulty

Rating: 4

Could make q2 a 1 sentence justification to make sure students understand why rather than just a 50/50

#### Coverage of the lesson's core

Rating: 5

#### Wording and possible misreadings

Rating: 5

#### Writing quality

Rating: 5

#### Alignment with the learning goal

Rating: 4

### Feedback

#### Useful

Rating: 5

#### Explains enough

Rating: 4

Include a concise model answer for q6—matching the format used in q5—that mentions parameter schemas alongside tool names and descriptions so the learner has a clear benchmark for full credit.

#### Personalized to how I like things explained

Rating: 5

### Compared with the previous step

### What the next step should fix

The next refinement pass should focus on closing the gap between understanding and demonstrating the skill, while adding lightweight deterministic checks across the pipeline.
