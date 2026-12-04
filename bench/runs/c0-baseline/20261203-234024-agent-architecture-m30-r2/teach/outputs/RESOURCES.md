# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, context rot, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens at the limit (one provider).
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definition and rough size of a token.
- [Docs: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Counting a request's tokens before sending it. Use for: budget estimates.
- [Docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Linked from the context windows page, not yet read in full. Use for: lowering the cost of repeated text.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, when memories are written.
- [Docs: Retrieval (LangChain)](https://docs.langchain.com/oss/python/langchain/retrieval)
  Chunks, embeddings, 2-step and agentic RAG.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Seen through search results only. Use for: history stored by the service and how it is billed.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/categories)
  People building agents with memory; centred on one framework. Use for: critique of a memory design.

## Gaps

- No source read yet on keyword search or on how to choose a chunk size.
