# Open misconception: the model is believed to run tools itself

Quiz 0001 shows that Riley believes the model executes tools (M4), and therefore that a request using three tools needs only one model call.
This should be corrected before context, memory or cost are taught, because all three depend on each step being a separate model call.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both wrong). Items q1 and q3 were correct (what defines an agent; a step limit as a safeguard).

**Implications:** The high-level loop trace in record 0002 did not establish who carries out each action. Have Riley label each step of a trace as model or program and count the model calls. Also open: M3, automatic memory between sessions (q6), to address when memory is taught.
