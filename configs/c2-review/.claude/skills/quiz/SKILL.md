---
name: quiz
description: Write a quiz and its answer key for the learner, with every question checked and reworded so it does not give its own answer away; use it when the learner specifically asks for a quiz or to be tested.
argument-hint: "What should the quiz cover, and how many questions?"
---

# Quiz

Write a quiz that the learner can only answer by knowing the idea, not by reading clues in the question.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.
Do it now; put any question for the learner at the end of your final message.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, the files in `learning-records/`, the lessons on the objective, and the earlier quizzes, keys and grades.
Then read `.claude/skills/teach/references/QUIZZES.md` and follow it.

## Steps

1. Pin down the objective, its id and the number of items asked for.
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read.
3. Draft the items and decide each answer.
4. Check every draft item for giveaways, as below, and reword each one that has any.
5. Write the draft to `drafts/NNNN-quiz.json` and `drafts/NNNN-key.json`, in the shapes `FORMATS.md` shows, with the Write tool, not a shell command.
6. Run the review loop, as below.
7. Write the final quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json` with the Write tool, once, exactly as `FORMATS.md` shows.
8. Finish with a short message that the quiz is ready, without the answers.

## The review loop

1. Start the `quiz-reviewer` subagent with the Agent tool, in the foreground.
   Give it the two draft paths, the objective's id and text, and nothing about your reasoning or which items you doubt.
2. Wait for its report before you go on.
3. If it ends in `REVISE`, fix each finding in the drafts, or note why you did not.
4. Run one review only: do not start a second reviewer.
   Instead, run the giveaway check below yourself on each item you changed, and confirm it still has one defensible answer.
5. Write `review-records/NNNN-quiz.md`: what the review flagged and what you changed.

## The giveaway check

Read each item as a learner who has not learned the idea but is good at taking tests.
The item gives itself away if that learner could pick the answer by any of these:

- **The stem states the deciding property.** It says outright the feature that settles the answer, such as telling the learner that something never changes when the question is whether it can change.
- **Matching words.** The correct option repeats or paraphrases the stem's wording more than the other options do.
- **Reasons that sort themselves.** When options carry reasons, only one reason fits the stem's facts, or the others are visibly false or beside the point.
- **A visible pair or odd one out.** Two options share a choice and one of their reasons is plainly weak, or one option differs in length, detail or tone.

Reword a failing item from a different angle, not by swapping synonyms:

- Describe what happens in a concrete case and let the learner infer the property, instead of naming it.
- Ask for the idea applied, predicted or diagnosed, instead of matched to its definition.
- Give each option a reason that is true in itself, so the learner must judge which one applies to this case.
- If the options still give it away, make it a `short` item.

Then run the check again, and confirm the reworded item still has exactly one defensible answer.

## Taking a quiz in the chat

Show the title, stems and options, never anything from `keys/`, and collect the answers.
When the learner has answered every item or asks for grading, use the `grade` skill.
Questions about an item before it is graded are for the `tutor` skill.
