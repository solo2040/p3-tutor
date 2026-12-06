# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context as a finite resource (context rot, attention budget), contrasts up-front with just-in-time retrieval, and covers compaction, structured note-taking and sub-agents. Use for: what to keep in context, what to save outside it, and when to use each technique.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, what happens when it is full, and compaction and context editing. Use for: the mechanics of the window and why long conversations cost more.
- [Paper: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (Lewis et al., NeurIPS 2020)](https://arxiv.org/abs/2005.11401)
  The original retrieval-augmented generation paper: a model's built-in knowledge (parametric memory) combined with a searchable index (non-parametric memory) that can be replaced to update knowledge. Use for: the origin and core idea of retrieval.

## Wisdom (Communities)

None added yet. Gap: a moderated community for people building document-question assistants; to be found in a later lesson.

## Gaps

- A high-trust, beginner-level explanation of chunking and embedding search for manuals (the search results were mostly research papers).
