---
name: grade
description: Grade the learner's answers to a quiz, with a verdict and brief feedback that explains the reasoning for each item; use it when the learner asks for grading or hands in a complete set of answers.
argument-hint: "Which submission should I grade?"
---

# Grade

Grade every answer and explain the reasoning briefly, so the learner sees why it is right, partly right or wrong.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.
Do it now; put any question for the learner at the end of your final message.
One answer offered to be checked before a quiz is handed in is not a grading request: use the `tutor` skill.

## Read first

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md`, the quiz and the submission.
Never read anything in `keys/`: a guard blocks it here, and the `grader` subagent does the grading.
If the answers came in the chat, first record them as a submission, as `FORMATS.md` shows.

## Steps

1. Start the `grader` subagent with the Agent tool, in the foreground, and wait for it.
   Give it the paths of the quiz and the submission, and `drafts/NNNN-sN-grades.json` to write.
   Do not grade the items yourself.
2. Run the review loop, as below.
3. Write the final `grades/NNNN-sN.json` with the Write tool, once, exactly as `FORMATS.md` shows.
4. Write a learning record for what the grades show, as `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` describes, and update `NOTES.md`.
5. Finish with the summary and the one next step.

## The review loop

1. Start the `grade-reviewer` subagent with the Agent tool, in the foreground.
   Give it the paths of the draft, the quiz and the submission, the grader's report, and nothing else.
2. Wait for its report before you go on.
3. If it ends in `REVISE`, fix each finding in the feedback, or note why you did not.
   Change a verdict only when the quiz, the submission and the grader's report show it is wrong.
   An analogy stays only when the idea is hard to follow after the plain explanation.
4. Run one review only: do not start a second reviewer.
5. Write `review-records/NNNN-sN-grade.md`: what the review flagged and what you changed.
