---
name: text-humanizer-humanize
description: "Use when asked to humanize, de-AI, make natural or polish the prose of an existing text or file in any language (an article, post, email, reply or documentation), to make it clearer or flow better, or to correct only its errors, without inventing facts; returns the complete final text with changes and open points and writes a file only on your choice. Not for translating, refactoring source code or writing a document from scratch. It replaces the absorbed humanize: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/text-humanizer/muro.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/text-humanizer/muro.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/text-humanizer/muro.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/text-humanizer/muro.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# Text Humanizer

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.


## Coordinated work

Start every request in the coordinated workflow. Read [Coordinated work](../text-humanizer/SKILL.md#coordinated-work) in the main skill. Include `text-humanizer-humanize` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/text-humanizer/muro.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../text-humanizer/prompts/classify.md).
