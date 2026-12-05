# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts against the window and what happens on overflow.
- [Docs: Glossary (Claude)](https://platform.claude.com/docs/en/about-claude/glossary)
  Token, context window and RAG definitions.
- [Docs: Using the Messages API (Claude)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Statelessness and resending history. Use for: the first model calls from code.
- [Docs: Pricing (Claude)](https://platform.claude.com/docs/en/about-claude/pricing)
  Per-token billing and cache multipliers. Use for: cost estimates; prices change, so recheck.
- [Docs: Memory concepts (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory; when memories are written.
- [Article: "Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, keyword search, lost chunk context. Use for: manual search design.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/unit0/discord101)
  Course community with question and showcase channels. Use for: design critique.
