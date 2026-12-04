# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, compaction, tool result clearing, note-taking, just-in-time retrieval. Use for: anything about what goes in the context. Primary source for lesson 0001.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and behavior at the limit. Use for: size and budget questions.
- [Docs: Conversation state (OpenAI)](https://developers.openai.com/api/docs/guides/conversation-state)
  Stateless calls, resending history, billing. Use for: first code that calls a model.
- [Article: "Contextual retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, BM25, embeddings, when to skip RAG. Use for: searching the manuals.
- [Docs: Memory overview (LangChain)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term and long-term memory, when to write memories. Use for: between-session design.
- [Help: Understanding and counting tokens (OpenAI)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Token rules of thumb. Use for: rough size and cost estimates.

## Wisdom (Communities)

- [Hugging Face Agents Course Discord](https://huggingface.co/learn/agents-course/unit0/discord101)
  Course community for agent builders. Use for: feedback on the assistant's design.
