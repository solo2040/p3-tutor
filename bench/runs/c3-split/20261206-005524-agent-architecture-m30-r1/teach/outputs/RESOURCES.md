# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 1. Use for: context budgets, compaction, note-taking, loading data when needed.
- [Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow errors, context rot. Use for: token budgets.
- [Using the Messages API (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history (seen in search results). Use for: first code that calls a model.
- [Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window, RAG. Use for: terminology and token estimates.
- [LangChain: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory. Use for: designing what is saved between sessions.
- [Anthropic: Contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, lost chunk context. Use for: searching the machine manuals.

## Wisdom (Communities)

- [LangChain forum](https://forum.langchain.com/)
  Discussion among people building agents (seen in search results). Use for: design critique.
