---
name: documentation-lookup
description: Answer library, framework, SDK, and API questions from current documentation through the Context7 MCP instead of training data. Use when the answer depends on current or version-specific behavior — setup, configuration, code examples, API references, or migration — even if the user never asks for docs.
---

# Documentation Lookup

Training data lags the libraries it describes, so answer from **current docs**. The Context7 tools carry their own rules for choosing a library ID, scoping a query, and call limits. This skill adds what they cannot know.

1. **Pin the library and version.** Read the version from the project's manifest or lockfile (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.lock`) before asking the user. If the question implies a library but names none, ask which one.
2. **Resolve, then query.** Call `resolve-library-id`, unless the user already gave an ID such as `/vercel/next.js`. Call `query-docs` with that ID, the version as `version`, and the project's language as `language`. A question that spans several concepts gets one query per concept.
3. **Answer from what came back.** When Context7 served a different version than the one asked for, name the version it served. When the docs do not cover the question, rephrase the query once, then state plainly which part the docs leave open.

When Context7 has no match for the library, say so and offer a web search.
