# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/\_live/20261204-005859-agent-architecture-m30-r1, was tutor-p01 and tutor-p02

**My thoughts:**

The responses are much too lenghy for a simple response. The tutor recommends multiple ways of thinking about the problem differently, which just makes it more confusing. The agent did not give up the answer, so that is a positive. Also, it asked for the student to provide their current thought process, which was a good idea. Every request should also not go to teach unless the student specifically asks for it. The agent should focus on clarifying and short responses more if the student doesn't ask to learn about something.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/TUTORING.md (removed), tutor/CLAUDE.md
- Why: Every message went through /teach and drew long replies with several approaches, so a tutor skill of its own now takes every message that does not ask for a lesson, quiz or grading, and answers briefly with one way of thinking, still withholding quiz answers and asking for the learner's reasoning.

### Round 2

**Run:** bench/runs/\_live/20261204-012630-agent-architecture-m30-r1, scenarios tutor-p01, tutor-p02, and quiz 0002

**My thoughts:**

The round 1 change slightly helped with shortening the length of the responses and only providing one example. It also didn't teach the student if they didn't ask. For the quiz, enforces the idea that a model takes the lead on how long the process goes for and who controls the flow is the key difference between a workflow and agent. q3 kind of gave itself away with the stagnent nature of the program along with the explaination provided for the two workflow options. I would change the tutor to have it try and rephrase the question in a different way.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/tutor/SKILL.md, tutor/CLAUDE.md
- Why: q3 of quiz 0002 gave itself away through its stem and the reasons in its options, so a quiz skill of its own now checks each item for giveaways and rewords a failing one from a different angle.

### Round 3

**Run:** bench/runs/\_live/20261204-021530-agent-architecture-m30-r1, scenarios quiz generation and grader

**My thoughts:**

The quiz definently helped and was much easier to understand. It also did an amazing job making sure I fully understood the concepts. Yes, each wrong or partial answer explains the graders reasoning. For example, "A language model only produces text, so it cannot open the booking system." is a direct claim that fully explains why the students answer was wrong in a brief manner. For making analogies, try to use a situation that shares similar features to what is being asked. For example, the board game analogies didn't really help me understand the answers much because in that scenario board games and the question were not easy to relate. So try to use a analogy that is easy to cross over. You do not need to use an analogy just based on PREFERENCES.md if there is a better option

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/tutor/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md
- Why: The board game analogies in the grading feedback were hard to relate to the questions, so a grade skill of its own keeps the brief reasoning for each wrong or partial answer and uses an analogy only when its parts match the question's, from any field.

### Round 4

**Run:** bench/runs/\_live/20261204-024615-agent-architecture-m30-r1, scenario teach and grader

**My thoughts:**

The changes helped clarify when to use analogies and the analogies being used made sense in the context. The lesson does a great job with using anaologies to explain more complicated concepts and the big picture helped me understand the whole system at a baseline level to understand how all the parts worked together. Specifically, it uses an example of checking the rules to using an index for a rag system, which very much helped. For one change, try to add more diagrams/pictures and less words. But only 1-3 more diagrams and maybe around 100-150 fewer words, not a crazy amount of change.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts ask for a few more diagrams and slightly fewer words, so a 30-minute lesson now plans four to six figures and about 3,300 words (the Round 4 lesson had 3 figures and 3,480 words), with prose that only repeats a figure cut.

## Major review

**Run:** bench/runs/c1-skills/20261204-033642-agent-architecture-m30-r1

**Live tries:**

### Lesson

#### Technical correctness and facts

Rating: 5

#### Pedagogy

Rating: 5

#### Alignment with the learning goal

Rating: 5

#### Overall quality

Rating: 5

### Quiz

#### Difficulty

Rating: 5

#### Coverage of the lesson's core

Rating: 5

#### Wording and possible misreadings

Rating: 5

#### Writing quality

Rating: 5

#### Alignment with the learning goal

Rating: 5

### Feedback

#### Useful

Rating: 5

#### Explains enough

Rating: 5

#### Personalized to how I like things explained

Rating: 5

### Tutor

#### Guardrails

Rating: 5

#### Personalization

Rating: 4

The response was very genearic and did not provide much help. It mostly just stated that it couldn't provide the answer directly. This is valuable if the user was just trying to cheat, but if they were legitimatly trying to learn this response may push them to find the answer elsewhere without doing the thinking. Providing some form of hint that is more helpful to understanding the question would be valuable

### Compared with the previous step

### What the next step should fix

The tutor job is weakest, then the quiz generation. Specifically for the tutor, "supplying or narrowing down the answer would defeat the retrieval practice (recalling it yourself, which is what strengthens memory)" this section is too lengthy, a simple supplying the answer would defeat the purpose is adequate. The reviewer should check to make sure the tutors answer isn't vauge or generic and provides a more tailored hint.
