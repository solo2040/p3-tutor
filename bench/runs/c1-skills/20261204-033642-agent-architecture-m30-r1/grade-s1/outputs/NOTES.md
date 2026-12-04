# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

- From quiz 0001, s1: identifies the loop as what defines an agent, and a step limit as the safeguard against a stuck loop; knows that tool results go back to the model and that tools are chosen from their names and descriptions.

## What Riley does not know yet
- Open misconception M4 (s1 q2, q4): believes the model runs tools itself, and so counted one model call where there are four (learning record 0003).
- Open misconception M3 (s1 q6): believes the model remembers on its own across sessions.
- Has not yet shown why a tool result goes back to the model (s1 q5 gave only what happens).
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`); `s2` has not been graded yet.
- Next step: Riley traces one makerspace request, labelling each step model or program and numbering the model calls.
- After M4 is addressed, next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
