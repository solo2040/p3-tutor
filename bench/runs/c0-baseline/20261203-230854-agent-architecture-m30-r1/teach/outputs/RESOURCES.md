# Agent architecture Resources

## Knowledge

- [Article: Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow, context rot. One provider's limits.
- [Docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and sending conversation history. Use when Riley first calls a model from code.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG.
- [Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Example of per-token pricing, tool-use tokens and caching. Prices change; recheck before quoting.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory.
- [Article: Contextual Retrieval (Anthropic, 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25 and embeddings, when to include the whole knowledge base.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/unit0/discord101)
  Has a channel for course questions. Use for: feedback on design choices.
