# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, compaction, note-taking, just-in-time retrieval. Use for: primary source on context and memory.
- [Context windows (Claude docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens on overflow. Use for: limits.
- [Conversation state (OpenAI docs)](https://developers.openai.com/api/docs/guides/conversation-state)
  Stateless requests, resent history, billing of earlier input. Use for: the general mechanic between steps.
- [Glossary (Claude docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG. Use for: definitions.
- [Lost in the Middle (Liu et al.)](https://arxiv.org/abs/2307.03172)
  Position effects in long inputs, on 2023 models. Use for: why more context can hurt.
- [Retrieval-Augmented Generation (Lewis et al.)](https://arxiv.org/abs/2005.11401)
  The RAG paper. Use for: background on retrieval.
- [Contextual retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, keyword versus meaning search, when to send a whole knowledge base. Use for: the manuals design.
- [Memory tool (Claude docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by the application, with safeguards. Use for: memory between sessions.

## Wisdom (Communities)

- [Hugging Face Forums, Beginners](https://discuss.huggingface.co/c/beginners/5)
  Use for: critique of a retrieval or memory design (post no student data).
