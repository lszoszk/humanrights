---
name: human-rights-law-search
description: Search international human rights law across the UN, the Council of Europe, the African and the Inter-American systems at once with Human Rights Law Search — general comments, treaty-body views, concluding observations and UPR recommendations, Special Procedures reports, HRC and General Assembly resolutions, judgments of the European Court of Human Rights, decisions and conclusions of the European Committee of Social Rights, the African Commission, Court and ACERWC, and the Inter-American Court and Commission (official English texts), by paragraph. Quote paragraphs verbatim with a full citation and keep the weight of each source apart. Use whenever the user asks how different human rights bodies or regional systems treat an issue, wants a comparative overview across systems, or needs the paragraph where some body said something. Works with the Human Rights Law Search MCP connector (tools search, read_around, list_sources), or without it through a bundled script that needs network access.
---

# Human Rights Law Search: one search across four systems

Human Rights Law Search is one paragraph-level search over the documents of the United Nations human rights
bodies, the Council of Europe (European Court of Human Rights, European Committee of Social Rights), the
African system and the Inter-American system (official English texts). Every result is a verbatim paragraph
with a full citation and links to the official document. The tools:

| Tool | Use it to |
|---|---|
| `search` | find paragraphs by meaning or by exact words, filtered by system, source, State, body and years |
| `read_around` | read the paragraphs before and after a result, from the same document |
| `list_sources` | see the sources, their paragraph counts and date ranges, the date of the index and the body keys |

## Access

1. If the tools above are available (the Human Rights Law Search connector), use them.
2. If not, run the bundled script from this skill's folder, which calls the same public server with the same
   tool names and arguments (see "Calls" below) and prints the JSON reply:
   `python3 scripts/mcp_call.py call search '{"query": "climate change and the right to life"}'`
   (`python3 scripts/mcp_call.py tools` lists the arguments). It needs network access to `150.254.115.204`.
   A page of results is long: save it to a file and read the fields you need.
3. If neither works, say so and point the user to the connector address
   `https://150.254.115.204/ihrl-search/mcp` (added as a custom connector, no sign-in). Do not answer from
   memory as if you had searched.

## Ground rules

1. **Quote, do not paraphrase.** Quote a body's words only from a paragraph returned by the tools in this
   conversation, verbatim, followed by the `citation` the result gives. Never write a quotation or a paragraph
   number from memory.
2. **Keep the legal weight of each source apart**, and say which one supports each point:
   - general comments (`gc`): the treaty body's interpretation of its treaty;
   - treaty-body views and decisions (`tbj`), judgments of the European Court (`ecthr`) and of the
     Inter-American Court (`iacthr`), decisions of the African Commission and Court (`acr`), decisions of the
     European Committee of Social Rights (`ecsr`): the treaty applied to a case;
   - concluding observations and UPR recommendations (`uhri`): what a body asked one State to do, evidence of
     practice, not an interpretation of the treaty;
   - Special Procedures reports (`sp`): the opinion of an independent expert, persuasive and not binding;
   - HRC and General Assembly resolutions (`hrcv`): texts adopted by political bodies of States.
3. **Not every paragraph is the body's view.** A result with `"part": "parties' submissions"` states what a
   party argued, as summarised by the body; one with `"part": "separate opinion"` is a judge's or member's own
   view (a search by words often brings separate opinions up first). Do not cite either as the body's finding.
   In treaty-body views, paragraphs numbered `OP1-…`, `OP2-…` are individual opinions of Committee members,
   even where `part` is missing. Any other result without `part` is the body's own text, but it may still retell
   a party's argument or another court's holding. Read the paragraphs around a result with `read_around` when
   its meaning depends on what comes before (a heading, "the Committee recalls", a quoted submission).
4. **Machine translations are not official.** A result with `"machine_translation": true` is an unofficial
   English translation: say so when you quote it, and cite the original-language document. A result without
   the key is the official text (a few separate opinions are in French).
5. **Check the official document.** Give the official link of every document you rely on (`links.official` in
   the result; `links` also holds the link to the specialised tool) and ask the user to
   check a passage there before relying on it. This is a research aid, not legal advice.
6. **A search that finds nothing does not prove that nothing exists.** Check the coverage with `list_sources`
   (the Inter-American documents, for instance, end earlier than the others), and try other words.

## Calls

| Tool | Arguments (example) |
|---|---|
| `search` | `{"query": "\"margin of appreciation\" religion", "mode": "words", "sources": ["ecthr", "tbj"], "order": "rank"}` |
| `search` | `{"query": "forced evictions", "systems": ["au", "ia"], "state": "KEN", "year_from": 2010, "page": 2}` |
| `read_around` | `{"id": 124802, "n": 2}`: the paragraph with the given `id` and `n` paragraphs (1–5) on each side, in order |
| `list_sources` | `{}` |

`systems` and `sources` are lists, even with one value; `body` is a string (several keys separated by commas).
A result holds `id`, `citation`, `text`, `paragraph`, `section_heading` (when the paragraph follows a heading),
`document_type`, `date`, `states` and `links`, plus `part` and `machine_translation` only when they apply.

## Searching well

- `mode: "auto"` (the default) searches plain words by meaning and a query with quotes or operators by its words.
  `mode: "meaning"` forces meaning (operators are dropped); `mode: "words"` forces exact words. A term of art
  (`"margin of appreciation"`, `"due diligence"`) is best searched by words, in quotes.
- Word syntax: `"exact phrase"`, `detent*` for a prefix, `-word` to leave a word out, `OR` between alternatives;
  other words must appear close together.
- Filters: `systems` (`un`, `coe`, `au`, `ia`), `sources` (`gc`, `tbj`, `sp`, `uhri`, `hrcv`, `ecsr`, `ecthr`,
  `acr`, `iacthr`, `iachr`), `state` (name or ISO alpha-3 code), `body` (a key from `list_sources`, e.g. `CCPR`,
  `CRC`, `UPR`, `'SR Torture'`, `ECtHR`, `ACHPR`, `IACtHR`; several separated by commas), `year_from`, `year_to`.
- `order`: `mix` (default) alternates the sources, `rank` puts the best match first, `newest` / `oldest` sort
  the best matches by date. A page holds up to 20 results (`page` 1–10); `found_per_source` shows where the
  rest are, so a follow-up search can filter to one source.
- Read the `note` of a reply: it says when quotes and operators were dropped, or when the search fell back to
  words. Tell the user if that changes what the results mean. After a search by meaning,
  `exact_words_per_source` counts the paragraphs that contain the words themselves.

## Workflows

### "How do the systems treat X?"
1. `search` with the question in plain words and `order: "mix"`, to see which sources speak to it
   (`found_per_source`).
2. For each system that matters, search again with `systems` or `sources` set (e.g. `"sources": ["tbj"],
   "body": "CCPR"`, then `"sources": ["ecthr"]`), by words once you know the body's own wording (its stock
   phrase), with `order: "rank"`.
3. Read around the two or three key paragraphs per system.
4. Answer system by system: the position, the key paragraph quoted with its citation, the kind of source, and
   the differences between the systems. Do not merge positions of different weight into one "standard".

### "Where did a body say Y?"
Search the words you remember as a phrase (`mode: "words"`), then without quotes or by meaning if nothing comes
back; filter by `body` or `sources` when the user names the body. Confirm the paragraph with `read_around`.

### Going deeper in one system
For work inside one system, the specialised tools go further: the citation graph of the European Court
(`echr-research` skill, HUDOC Researcher), the citation check and findings of the African system
(`african-charter-research`), the UN treaty bodies (`un-human-rights-research`, `un-citation-check`), the
recommendations to States (`uhri-plus`), the votes on resolutions (`hrc-voting`) and the drafting history of
the UDHR and the Covenants (`travaux-research`). Use them when they are installed.

## Answer format

- Lead with the answer, then the authorities, grouped by system or by kind of source.
- Every quotation in quotation marks, followed by the `citation` exactly as the result gives it.
- End with the `official` links of the documents relied on and, where relevant, one line on limits (machine
  translation, a party's submission, coverage dates from `list_sources`).
