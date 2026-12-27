# Contributing

The best contribution is a real switch between two agents. Open an issue and tell us:

- which two agents, and how each one reached the folder;
- what the second one understood without help;
- what it got wrong or had to ask;
- which rule or file would have prevented it.

**Remove personal data first.** Issues and pull requests are public.

Also welcome: instructions for more tools, importers for provider exports, translations, and simpler wording.

Before a pull request:

```bash
python3 -m unittest discover tests
python3 oic.py check example
```

Open an issue before changing [the protocol](docs/PROTOCOL.md). It should stay one page, work without software, and favour no provider.

The images are HTML pages in `assets/src`. They use the Bricolage Grotesque font: run `npm install @fontsource-variable/bricolage-grotesque` in the repository root before opening them.
