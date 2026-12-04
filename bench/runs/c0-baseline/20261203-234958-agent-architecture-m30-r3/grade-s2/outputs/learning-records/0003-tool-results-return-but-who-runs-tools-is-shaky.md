# Riley knows tool results go back to the model, but who runs tools and why loops need limits are not solid

Riley can say that the model outputs a tool request and that the result returns as the model's next input so it can decide what to do next.
Still open: M4 (Riley's reasoning said the model runs one tool itself per call), M6 (expected a stuck agent to succeed if left running), and relying on a tool's name alone rather than its description.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (right count, M4 in the reason); q6 partial.

**Implications:** Revisit these with fresh retrieval questions before building on them.
Tool descriptions matter for the mission goal of writing one for a makerspace tool.
