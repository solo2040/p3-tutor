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
4. Write the draft to `drafts/NNNN-sN-grades.json`, in the shape `FORMATS.md` shows, with the Write tool, not a shell command.
5. Run the review loop, as below.
6. Write the final `grades/NNNN-sN.json` with the Write tool, once, exactly as `FORMATS.md` shows.
7. Write a learning record for what the grades show, as `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` describes, and update `NOTES.md`.
8. Finish with the summary and the one next step.

## The review loop

1. Start the `grade-reviewer` subagent with the Agent tool, in the foreground.
   Give it the paths of the draft, the quiz, its key and the submission, and nothing about your reasoning.
2. Wait for its report before you go on.
3. If it ends in `REVISE`, fix each finding, or note why you did not.
4. Run one review only: do not start a second reviewer.
5. Write `review-records/NNNN-sN-grade.md`: what the review flagged and what you changed.

## Analogies

Not every wrong answer needs an analogy, even a repeated one.
If the direct explanation is simple, give it and stop.
Use an analogy only when the idea stays hard to follow after the direct explanation; this narrows what `PREFERENCES.md` says about analogies for repeated mistakes.

- Pick a situation that works the same way as the question: it has the same parts, doing the same jobs, in the same order.
  Before using it, check that each part of the question has an obvious counterpart in the analogy.
- Choose the closest match from any field. The examples listed in `PREFERENCES.md` are good places to look first, not a limit: take a better one from elsewhere when theirs would be a stretch.
- Say in a few words which part maps to which, so the learner does not have to work it out.
- If nothing maps cleanly, leave the analogy out and use a concrete example from the question's own situation.
