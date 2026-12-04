# Open: who runs the tools, and what stops the loop

Riley wrote that the model runs each tool itself (M4), and chose to let a stuck agent keep running instead of adding a step limit (M6).
Neither is corrected yet, and both affect the makerspace design: the program has to execute tools and cap steps, which also caps cost.

**Evidence:** quiz 0001, submission s2, items q4 (M4) and q3 (M6). On q2 Riley correctly picked that the model outputs a request, so the M4 idea is mixed rather than uniformly held.

**Implications:** Recheck both with fresh questions that ask Riley to explain, not just pick an option. Also revisit that the model chooses tools from their full descriptions, not only their names (q6), before Riley writes a tool definition.
