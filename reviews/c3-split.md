# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261205-233444-agent-architecture-m30-r1, is c2-review full run

**My thoughts:**

For some of the check yourself questions in the lesson, they can be poorly formatted and hard to understand. For example, adding a blank memory-plan decision table at the end of the practice section would definently help.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/practice-designer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Some check-yourself questions were poorly formatted and hard to understand, so a practice designer now writes them with clear layout rules and a blank table to fill in when a task has several parts.

### Round 2

**Run:** bench/runs/\_live/20261206-001455-agent-architecture-m30-r1

**My thoughts:**

Subagent helped with both making more readable, cleaner check yourself questions and added the fillable memory-plan decision table. However, the length ratio of 0.76 indicates the lesson doesn't take 30 minutes, so adding a lesson planner/pacing architect first to determine a tight section-by-section buleprint with word-count caps, minute budgets, and concept boundaries would help.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: The length ratio of 0.76 suggested the lesson fell short of 30 minutes, so a lesson planner now writes a section-by-section blueprint first, with minute budgets, word targets and caps, and concept boundaries.

## Major review

**Run:** bench/runs/c3-split/20261206-005524-agent-architecture-m30-r1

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

### Compared with the previous step

### What the next step should fix

Next steps should focus on adding cheap deterministic checks that keep the quality to improve cost metrics
