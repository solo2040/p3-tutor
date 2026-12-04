# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what goes in context. Primary source for O3.
- [Docs: "Memory overview" (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, kinds of memory, when to write. Use for: memory design.
- [Article: "Contextual retrieval" (Anthropic)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG steps, embeddings, BM25, lost chunk context. Use for: searching the manuals.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow. Use for: limits.
- [Docs: "Using the Messages API" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Stateless requests and resending history. Use for: first model calls from code.
- [Docs: Glossary (Claude Platform)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token and related terms.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Help forum with a general discussion area for agent applications. Use for: critique of a design.
