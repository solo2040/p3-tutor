# Open misconception: the model runs tools itself (M4)

On the first attempt at quiz 0001, Riley described the model opening the booking system and running three tools inside a single call, so the split between the model (requests) and the program (runs tools, calls the model again) was not yet in place.
This matters for the assistant's design and its cost per request, so check it before building on the agent loop.

**Evidence:** quiz 0001, submission s1, items q2 and q4. Item q6 also showed M3 (the model remembers earlier sessions on its own). Items q1 and q3 were correct.

**Implications:** s1 was taken on the day of the agent-loop session. The later attempt, s2, is not yet graded and may show a different picture. When teaching memory, start from the point that the program must save information and put it into the model's input.
