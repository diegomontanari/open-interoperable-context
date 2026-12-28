# Walkthrough: a second brain and more than one AI

You have a folder of notes. Some are about work, some are nobody's business. You want several AIs to help with one project without handing any of them the whole folder.

The example is a talk about sleep. The names are invented, the commands are real.

## 1. Point, don't copy

Create the project next to your notes, not inside them.

```bash
python3 oic.py new ~/context sleep-talk "A ten minute talk about sleep"
```

In `projects/sleep-talk/manifest.md`, say what matters and what is off limits:

```markdown
| Source | Where | Trust it for |
| --- | --- | --- |
| Main idea | `~/notes/ideas/sleep.md` | what I want to say |
| Night shift story | `~/notes/stories/night-shift.md` | the opening |
| Study notes | `~/notes/reading/sleep-studies.md` | numbers and references |

- **Never send out:** `~/notes/diary/`, `~/notes/health/`
```

## 2. Send the first packet

```bash
python3 oic.py packet ~/context sleep-talk \
  ~/notes/ideas/sleep.md ~/notes/stories/night-shift.md ~/notes/reading/sleep-studies.md \
  > packet.md
```

Open `packet.md` and review the list and the text before sending it. The script refuses to build it if it finds something that looks like a key or token, but it cannot tell what is private: that check is yours.

Paste it into the first AI and work on the draft. At the end, say "hand off".

## 3. Bring the answer back

```bash
python3 oic.py handoff ~/context sleep-talk claude
```

This creates an empty handoff and prints its path. Paste the AI's answer in it, below the header. If the AI made something inside its app, such as an artifact, download it or copy it into a file: here the draft goes with your notes, in `~/notes/talks/sleep-draft.md`.

An agent that can open the context folder does this step by itself.

## 4. Ask another AI for feedback

```bash
python3 oic.py packet ~/context sleep-talk ~/notes/talks/sleep-draft.md > packet.md
```

The second packet does not automatically include the original study-note files, but it still contains the project's memory and any open handoffs, which may summarise those notes or the first AI's reasoning. For a genuinely independent read, send just the draft and a short brief you have reviewed. Check the text of any packet before sharing it.

## 5. Decide

You now have two open handoffs, and they may disagree. Open one agent in `~/context` and say "consolidate". It shows you the conflicts, you choose, and only your choices become `decided` in `memory.md`.

Next month a third AI, perhaps one that does not exist today, starts from there.

## What this does not protect

A packet limits what you paste. It does not limit an agent that already has access to your whole disk: open that agent in `~/context`, and give it other folders one at a time.
