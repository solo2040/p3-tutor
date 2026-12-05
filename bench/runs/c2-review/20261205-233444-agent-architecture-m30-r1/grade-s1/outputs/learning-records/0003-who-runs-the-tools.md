# Riley recognises the loop but has the model running the tools

On the first attempt at quiz 0001, Riley identified what makes a system an agent and chose a step limit for a stuck loop, but twice had the model run tools itself (M4), including counting one model call where there are four.
This needs correcting before context and cost, since each tool step is a separate model call.

**Evidence:** quiz 0001, submission s1: q1 and q3 correct; q2 and q4 wrong (M4); q5 partial (result returned to the model, no reason given); q6 partial (tool descriptions right, but claimed the model remembers earlier sessions on its own, M3).

**Implications:** Revisit the division of work between model and program. When teaching memory, address M3 directly: anything remembered between sessions is saved and re-supplied by the program. Submission s2 (four days later) is still ungraded and may show whether these persist.
