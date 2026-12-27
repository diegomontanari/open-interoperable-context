---
name: interoperable-context
description: Start from, or leave a handoff in, a person's portable context folder. Use when beginning work on one of their projects, when they say "continue", "pick up where we left off", "hand off", "checkpoint", "prepare a packet" or "consolidate", or when a session is about to end.
---

# Interoperable context

Find the context folder: the nearest parent directory containing both `AGENTS.md` and `projects.md`. If there is none, ask where it is.

**Starting.** Follow "Before you work" in its `AGENTS.md`. Then say in two lines where the project stands and what you will do next.

**Checkpoint or hand off.** Write a new file, `projects/<id>/handoffs/YYYY-MM-DD-HHMM-<agent>.md`, from `projects/_template/handoffs/HANDOFF.md`. Never overwrite an existing handoff. First save everything you made as ordinary files, where the manifest says or in the project's `outputs/`, then list each path under "Outputs".

**Preparing a packet for another tool.** Collect the project's own files, plus only the notes the task needs. Leave out anything the manifest marks "Never send out". Show the person the list of what is included and wait for their yes before anything is sent.

**Consolidating.** Only when the person asks:

1. Read every handoff with `status: open`, oldest first.
2. Move durable facts and the person's decisions into `memory.md`, each with a date and a source. Keep the kind honest: a suggestion stays `proposed`.
3. If two handoffs conflict, show both to the person. Do not pick one silently.
4. Rewrite `state.md`, then set those handoffs to `status: consolidated`. Change nothing else in them.
