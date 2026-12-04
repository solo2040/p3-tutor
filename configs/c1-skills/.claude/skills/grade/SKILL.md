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

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, the files in `learning-records/`, the quiz, its key, the submission, and the lesson on the quiz if there is one.
Then read `.claude/skills/teach/references/GRADING.md` and follow it.
If the answers came in the chat, first record them as a submission, as `FORMATS.md` shows.

## Steps

1. Grade every item: a verdict, the misconception if the response shows one, and feedback.
2. For each wrong or partial answer, state directly, in a sentence, the fact that shows why it falls short, then give the right idea.
3. Check every analogy, as below.
4. Write `grades/NNNN-sN.json` exactly as `FORMATS.md` shows.
5. Write a learning record for what the grades show, as `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` describes, and update `NOTES.md`.
6. Finish with the summary and the one next step.

## Analogies

Use an analogy only when it makes the answer easier to understand than the direct explanation alone.

- Pick a situation that works the same way as the question: it has the same parts, doing the same jobs, in the same order.
  Before using it, check that each part of the question has an obvious counterpart in the analogy.
- Choose the closest match from any field. The examples listed in `PREFERENCES.md` are good places to look first, not a limit: take a better one from elsewhere when theirs would be a stretch.
- Say in a few words which part maps to which, so the learner does not have to work it out.
- If nothing maps cleanly, leave the analogy out and use a concrete example from the question's own situation.
