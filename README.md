<p align="center"><img src="assets/cover.png" alt="Open Interoperable Context (for everyone). Change the agent, keep the context." width="100%"></p>

I hit a usage limit in the middle of a project. Another AI was one click away, and it knew nothing: not the goal, not the decisions, not what I had already rejected. The only one who could have briefed it was the one I could no longer talk to.

It felt like losing a piece of my own memory, because I was. I had been thinking inside something I only rented.

**Open Interoperable Context lets you switch AI tools without losing your work.** It is a folder of ordinary text files (Markdown) and a few rules for using them. No account, no server, no special software required. The intelligence can be rented. The memory stays yours.

<p align="center"><img src="assets/map.png" alt="Agents you can swap, in the cloud or local, on one side. Sources that stay put on the other. Your context running between them." width="100%"></p>

## How it works

<p align="center"><img src="assets/switch.png" alt="One agent reads the context, works, saves handoffs and hits its limit. The next agent reads the same context and continues." width="100%"></p>

1. **Read.** The AI reads your instructions and the project you choose.
2. **Work.** It follows your rules and uses the original files you point it to.
3. **Hand off.** It saves its work and a short note explaining what is done and what remains. Another AI can continue from there.
4. **Consolidate.** When you ask, one AI brings those notes together and updates the project's memory.

At every step the AI extends you and does not replace you: it can suggest, but only you decide, and what it leaves behind is plain text you can read and continue without it.

The full rules fit on one page: [the protocol](docs/PROTOCOL.md).

## What's in the folder

Think of it as the part of your memory that you share with machines: who you are, what you are working on, what you decided and why.

<p align="center"><img src="assets/folder.png" alt="The context folder: profile, projects with manifest, state, memory, handoffs and outputs, and history, with who writes each one." width="100%"></p>

For each project, four files do most of the work:

| File | Holds | So the next agent |
| --- | --- | --- |
| `manifest.md` | Goal, sources, boundaries | Knows what you want, and what is off limits |
| `state.md` | Where things stand now | Starts from today, not from zero |
| `memory.md` | Facts and decisions that stay true | Does not propose again what you rejected |
| `handoffs/` | One file per session or milestone | Picks up where the last one stopped |

The folder is a map: your code, notes and documents stay where they are, and the manifest points to them. [The protocol](docs/PROTOCOL.md#1-what-lives-where) has the full table.

**A suggestion is not a decision.** Each entry in the memory says what it is and where it came from, so the next AI knows what you actually chose:

```markdown
- [decided] 2026-02-10 · Three events per issue, never more (source: Sam)
- [rejected] 2026-02-17 · Separate adults and children editions: twice the work (source: Sam)
- [proposed] 2026-03-03 · Put the event date in the subject line (source: handoffs/…)
```

See a [complete example project](example/projects/library-newsletter), with a handoff written just before a limit.

## Where your things end up

Owning your memory means knowing where it is. Nothing here lives in this repository or in a service of ours.

| What | Where it stays |
| --- | --- |
| Goal, decisions, state, handoffs | Your context folder, on your computer |
| Pages, tables and texts an agent makes | The project's `outputs/`, or the place you name in the manifest |
| Code and notes you already have | Where they are now. The folder only points to them |
| The conversation itself | With the provider, until you export it to `history/` |

**Your work should be yours to open.** A page that only opens inside one app is not a finished file you can keep. Agents must save a copy that works without them and list it in the handoff. `python3 oic.py check ~/context` reports listed files that are missing, but it cannot notice something an agent never mentioned.

An agent can save here only if it can open the folder. A web chat can't, so you save its files yourself. And whatever a cloud agent reads still passes through its provider.

## Local or cloud

The folder is the same for a small model running on your computer and for the most powerful one you can rent. So you can choose by task, not by habit:

| Closer to home, a local model | Harder work, a cloud model |
| --- | --- |
| Transcribing your voice notes | Difficult reasoning |
| Searching and tidying personal notes | Deep research |
| Working offline | Serious code |
| Preparing the packet for a cloud model | Working on that packet, and nothing else |

You need an app that runs a local model and can read files: this project gives it the context, not the model. With no local model it all still works, and you prepare the packets yourself.

## Example: you have a second brain

A second brain is where your memory already lives, and the best reason not to hand it over whole. Say you keep two thousand notes in Obsidian, or in any folder: ideas, projects, but also a diary, your health, your money. You are preparing a talk, and you want help from more than one AI.

<p align="center"><img src="assets/packets.png" alt="From a second brain, three notes go to Claude and one draft goes to ChatGPT. Everything else stays home." width="100%"></p>

The notes stay where they are. The project's manifest points to the few that matter. Each AI gets a **context packet**: a single text containing your rules, profile, project details, memory, open handoffs and any extra notes you choose to include.

You can paste it into a chat without giving the AI access to your folders. The packet lists its contents; read both the list and the text before sending. The helper does not know which information is private. [More on packets](docs/PROTOCOL.md#3-packets).

```bash
python3 oic.py packet ~/context my-talk ~/notes/idea.md ~/notes/story.md ~/notes/data.md
python3 oic.py packet ~/context my-talk ~/notes/draft.md
```

The first goes to Claude to help write a draft. The second goes to ChatGPT for feedback. The original notes are not automatically attached again, but open handoffs or the project's memory may contain summaries of them. For a genuinely independent read, send only the draft and a short brief you have reviewed. Both AIs can return a handoff, and you decide what becomes memory. If you run a local model, it can search the notes and suggest which ones to include, and the two thousand stay home. You choose not only which AI to use, but what it gets to know.

[The full walkthrough](docs/SECOND-BRAIN.md) shows every step.

## Start

### Let your AI do it

Open an AI that can work with files on your computer, such as Codex or Claude Code, and paste this:

```text
Set up a portable context folder for me, using
https://github.com/diegomontanari/open-interoperable-context
Read its README and docs/PROTOCOL.md first, and look at oic.py before running it.
Create the folder in ~/context. If something is already there, stop and ask.
Then interview me, a few questions at a time: who I am, how I like to work, and one
project I am working on now. Fill in profile/ and the project's manifest from my answers.
Point to my files, do not copy them, and do not open anything I have not named.
Do not publish or send anything. At the end, run the check and show me what you wrote.
```

### Or do it yourself

```bash
git clone https://github.com/diegomontanari/open-interoperable-context
cd open-interoperable-context
python3 oic.py init ~/context
python3 oic.py new ~/context my-project "What it is, in one line"
```

Fill in `profile/` and the project's `manifest.md`, then open your agent in `~/context` and ask it to continue `my-project`. You can also copy the [`template`](template) folder by hand: the script is only a convenience.

**Keep your own context folder private.** This repository is public, yours should not be.

| Your agent | How it gets in |
| --- | --- |
| Codex, and others that read `AGENTS.md` | Open it in the folder |
| Claude Code | Open it in the folder: `CLAUDE.md` imports `AGENTS.md` |
| Gemini CLI | Set `context.fileName` to `AGENTS.md` |
| A web chat that can't see your files | Paste the output of `python3 oic.py packet ~/context my-project` |
| A cloud agent | Connect it to a private repository holding the folder |

## Why "open"

<p align="center"><img src="assets/open.png" alt="A signed letter says where to go. Its signature becomes the thread that runs through a folder you can start today." width="100%"></p>

In December 2026 OpenAI, Notion, Microsoft and NVIDIA published the [Interoperable Context letter](https://interoperable-context.org/letter), committing to shared standards for moving context between agents. It is a direction, not yet a format. It also accepts that conversation histories and memories may stay private to each platform.

This project starts from the other end: your files, today, including the history and memory you choose to keep. It builds on what the letter names, [`AGENTS.md`](https://agents.md) for instructions and Agent Skills for [the handoff skill](template/skills/interoperable-context/SKILL.md), and should adopt better standards as they arrive.

This is an independent project, not affiliated with the letter or its signatories.

## Manifesto

<p align="center"><img src="assets/manifesto.png" alt="Rent the intelligence, own the memory. Agents come and go along the thread; your memory stays, and grows." width="100%"></p>

**Memory is part of the mind.** We think with what we have written down. When an AI holds our notes, our decisions and the thread of our work, it holds a piece of how we think. That piece should not come with a subscription.

**Intelligence can be rented. Memory should be owned.** Models will change, improve, get expensive, run out at the worst moment. Use the best one available, and be able to leave it tomorrow with everything you know.

**Local for what is intimate, cloud for what is hard.** A model on your own machine can transcribe, search and tidy your notes without them leaving home. The most powerful models can take on the hardest work: difficult reasoning, research, serious code. You need both, and the border between them is yours to draw.

**Send a packet, not your life.** A second brain holds projects next to diaries. A tool that helps with one has no claim on the other. Choosing a model is half of the freedom. Choosing what it gets to know is the other half.

**An extension, not a replacement.** The test is simple: when the AI stops, can you still find your work, understand it and go on? If not, it was not extending you.

**Open, or it is only for a few.** Few people can build this for themselves. Owning your own context should not take an engineer. It should take a folder.

This includes us: if something better comes along, take your files and go.

## Contribute

Owning your context should be easy for people who don't write code, and we are not there yet. Version 0.1 is a draft that needs other people's habits and tools. The most useful thing you can send is a report of a real switch: which two agents, what survived, what got lost. See [CONTRIBUTING.md](CONTRIBUTING.md).

[MIT license](LICENSE)
