# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what the assistant keeps in context.
- [Docs: Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward one provider's window and what happens on overflow. Use for: sizing and token budgets.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Stateless requests, resending history, billing of earlier input. Use for: between-steps memory and cost.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory; semantic, episodic, procedural. Use for: designing what is saved between sessions.
- [Article: "Contextual Retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  Basic RAG, BM25 and embeddings, chunks losing context. Use for: finding pages in long manuals.
- [Glossary: Token (Harvard Chan)](https://hsph.harvard.edu/advanced-learning-academy/news/token/)
  Plain definition of a token. Use for: a quick refresher. Seen in search results only.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/categories)
  Has a category on agent design for stateful agents; centered on one framework. Seen in search results only. Use for: critique of a memory design.
