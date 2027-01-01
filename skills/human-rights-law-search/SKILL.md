---
name: human-rights-law-search
description: Search international human rights law across the UN, the Council of Europe, the African and the Inter-American systems at once with Human Rights Law Search (English texts, by paragraph) – human rights treaties article by article, general comments, treaty-body views, concluding observations, UPR recommendations, reports of Special Procedures and commissions of inquiry, UN resolutions, judgments and decisions of the European Court of Human Rights, the European Committee of Social Rights, the African Commission, Court and ACERWC, the Inter-American Court and Commission. Quote paragraphs verbatim with a full citation and keep the weight of each source apart. Use whenever the user asks which treaties protect a right, how human rights bodies or regional systems treat an issue, wants a comparative overview, or needs the text of an article or the paragraph where a body said something. Works with the Human Rights Law Search MCP connector, or without it through a bundled script that needs network access.
---

# Human Rights Law Search: one search across four systems

Human Rights Law Search is one paragraph-level search over the documents of the United Nations human rights
bodies, the Council of Europe (European Court of Human Rights, European Committee of Social Rights), the
African system and the Inter-American system (official English texts, or machine translations given with the
original), together with the texts of the main human rights treaties of the four systems. Every result is a
paragraph with a full citation and links to the official document. The tools:

| Tool | Use it to |
|---|---|
| `search` | find paragraphs by meaning or by exact words, filtered by level, system, source, State, body and years; open a treaty article or a document named in the query |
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
   number from memory. `read_around` gives the paragraphs without a citation: take the one of the search result
   and change the paragraph (or article) number to the one returned.
2. **Keep the legal weight of each source apart**, and say which one supports each point:
   - treaty texts (`treaty`, `treatycoe`, `treatyau`, `treatyia`): the text that binds the States parties. The
     search holds no ratifications or reservations, so check at the depositary whether a State is bound. The
     Universal Declaration is in `treaty` as well, although it is a General Assembly resolution;
   - general comments (`gc`): the treaty body's interpretation of its treaty;
   - treaty-body views and decisions (`tbj`), judgments of the European Court (`ecthr`) and of the
     Inter-American Court (`iacthr`), decisions of the African Commission and Court (`acr`), decisions of the
     European Committee of Social Rights (`ecsr`): the treaty applied to a case;
   - decisions in `ecthr` (`"document_type": "Decision"`, "(dec)" in the citation): mostly rulings on
     admissibility, so call them decisions and never judgments. A citation with "Commission Decision" belongs to
     the former European Commission of Human Rights, even though `body` says `ECtHR`. The formation of a decision
     (Chamber or Committee) is not given, so check it in HUDOC;
   - reports of the Inter-American Commission (`iachr`) and opinions of the Working Group on Arbitrary Detention
     (`wgad`): findings on individual cases by a body that is not a court;
   - recommendations to one State (`uhri`): concluding observations of the treaty bodies, UPR recommendations made
     by other States, and recommendations of the Special Procedures. Read `body` to tell them apart. They are
     evidence of practice, not an interpretation of the treaty. `co` holds recent concluding observations in full;
   - Special Procedures reports (`sp`) and country visits (`spv`): the opinion of an independent expert, persuasive
     and not binding;
   - commissions of inquiry and fact-finding missions (`coi`): findings of fact under the mandate given to them;
   - HRC and General Assembly resolutions (`hrcv`): texts adopted by political bodies of States.
3. **Not every paragraph is the body's view.** A result with `"part": "parties' submissions"` states what a
   party argued, as summarised by the body; one with `"part": "separate opinion"` is a judge's or member's own
   view (a search by words often brings separate opinions up first). Do not cite either as the body's finding.
   In treaty-body views, paragraphs numbered `OP1-…`, `OP2-…` are individual opinions of Committee members,
   even where `part` is missing. Any other result without `part` is the body's own text, but it may still retell
   a party's argument or another court's holding. Read the paragraphs around a result with `read_around` when
   its meaning depends on what comes before (a heading, "the Committee recalls", a quoted submission).
4. **Machine translations are not official.** A result with `"machine_translation": true` is an unofficial
   English translation: say so when you quote it, and cite the original-language document. Where the result
   gives the `original` text, quote that one. A result without the key is the official text (a few separate
   opinions are in French). A result with `shortened_text` is an abridged UN recommendation from 2006–2011: take
   the quotation from the official document.
5. **Check the official document.** Give the official link of every document you rely on (`links.official` in
   the result; `links` also holds the link to the specialized tool) and ask the user to
   check a passage there before relying on it. This is a research aid, not legal advice.
6. **A search that finds nothing does not prove that nothing exists.** Check the `level` first (see "Searching
   well"), then the coverage with `list_sources` (the reports of the Inter-American Commission, for instance,
   end in 2023), and try other words. Two known gaps:
   - treaties: the UN human rights treaties with their optional protocols, the Universal Declaration, the 1951
     Refugee Convention, the European Convention with Protocols Nos 1, 4, 6, 7, 12, 13 and 16, the revised
     European Social Charter, the American Convention, the African Charter and the Maputo Protocol. Others (e.g.,
     the 1961 European Social Charter, the Protocol of San Salvador) are missing;
   - decisions in `ecthr`: about half of the decisions of the Court in HUDOC (uncited strike-out decisions of the
     lowest importance level are left out), but only about a hundred of the former Commission (1986–1997). For
     others, send the user to HUDOC.

## Calls

| Tool | Arguments (example) |
|---|---|
| `search` | `{"query": "\"margin of appreciation\" religion", "mode": "words", "sources": ["ecthr", "tbj"], "order": "rank"}` |
| `search` | `{"query": "forced evictions", "systems": ["au", "ia"], "state": "KEN", "year_from": 2010, "page": 2}` |
| `search` | `{"query": "solitary confinement", "level": 3, "body": "SR Torture"}` |
| `search` | `{"query": "Article 8 ECHR; Article 17 ICCPR", "mode": "words"}`: both articles, in `documents_named_in_query` |
| `read_around` | `{"id": 124802, "n": 2}`: the paragraph with the given `id` and `n` paragraphs (1–5) on each side, in order |
| `list_sources` | `{}` |

`systems` and `sources` are lists, even with one value; `body` is a string (several keys separated by commas).
A result holds `id`, `citation`, `text`, `paragraph`, `section_heading` (when the paragraph follows a heading),
`document_type`, `date`, `states` and `links`, plus `part`, `machine_translation`, `original` and
`shortened_text` only when they apply.

## Searching well

- `level` sets which documents are searched: `1` = treaty texts, case law and general comments; `2` (the default)
  adds concluding observations; `3` adds Special Procedures reports and country visits, the UPR, resolutions and
  commissions of inquiry. Use `3` for an overview, for a new topic and for facts about a country. Sources
  missing from `found_per_source` were left out by the level and may still hold results. At level 2, `uhri` is
  listed without the recommendations of the UPR, the SPT and the Special Procedures. Sources named in `sources`
  are searched in full at any level.
- With a `body` whose documents are on level 3 (`UPR`, `HRC`, `CHR`, `GA`, `SR …`, `IE …` and most `WG …`), set
  `"level": 3`. At the default level such a search returns zero results and gives no warning.
- Naming a document opens it: a treaty article ("Article 8 ECHR", "Article 14 Maputo Protocol"), a UN symbol with
  a paragraph ("CRC/C/GC/12, para. 70"), an application number or a case name. It comes back in
  `documents_named_in_query` without its text, so read it with `read_around` and the `id` given there. Write
  "African Charter" in full, as `ACHPR` is read as the African Commission. Several documents can be named in one
  query (the first five are returned). Compare the list with what you asked for: a document that did not come back
  was not recognized or is missing here, at times without a note. Say so and do not cite it from memory.
- `mode: "auto"` (the default) searches plain words by meaning and a query with quotes or operators by its words.
  `mode: "meaning"` forces meaning (operators are dropped); `mode: "words"` forces exact words. A term of art
  (`"margin of appreciation"`, `"due diligence"`) is best searched by words, in quotes.
- Word syntax: `"exact phrase"`, `detent*` for a prefix, `-word` to leave a word out, `OR` between alternatives;
  other words must appear close together.
- Filters: `systems` (`un`, `coe`, `au`, `ia`), `sources` (`treaty`, `treatycoe`, `treatyau`, `treatyia`, `gc`,
  `tbj`, `wgad`, `uhri`, `co`, `sp`, `spv`, `hrcv`, `coi`, `ecthr`, `ecsr`, `acr`, `iacthr`, `iachr`),
  `state` (name or ISO alpha-3 code), `body` (a key from `list_sources`, e.g. `CCPR`, `CRC`, `UPR`, `'SR Torture'`,
  `ECtHR`, `ACHPR`, `IACtHR`; several separated by commas), `year_from`, `year_to`.
- `order`: `mix` (default) alternates the sources, `rank` puts the best match first, `newest` / `oldest` sort
  the best matches by date. A page holds up to 20 results (`page` 1–10); `found_per_source` shows where the
  rest are, so a follow-up search can filter to one source.
- Read the `note` of a reply: it says when quotes and operators were dropped, or when the search fell back to
  words. Tell the user if that changes what the results mean. After a search by meaning,
  `exact_words_per_source` counts the paragraphs that contain the words themselves.

## Workflows

### "How do the systems treat X?"
1. `search` with the question in plain words, `"level": 3` and `order: "mix"`, to see which sources speak to it
   (`found_per_source`). Then search the treaty texts alone (next workflow), so that the answer starts from the
   provisions.
2. For each system that matters, search again with `systems` or `sources` set (e.g. `"sources": ["tbj"],
   "body": "CCPR"`, then `"sources": ["ecthr"]`), by words once you know the body's own wording (its stock
   phrase), with `order: "rank"`.
3. Read around the two or three key paragraphs per system.
4. Answer system by system: the position, the key paragraph quoted with its citation, the kind of source, and
   the differences between the systems. Do not merge positions of different weight into one "standard".

### "Which treaties protect X?" and "What does Article N say?"
1. For a right, `search` in plain words with `"sources": ["treaty", "treatycoe", "treatyau", "treatyia"]` and
   `order: "rank"`. For a known article, name it in the query.
2. Read the whole article with `read_around` (`n` up to 5): each numbered paragraph is a separate result, and the
   limitation clause is often the next one.
3. Quote the provision with its `citation`, then look for its interpretation in the case law and general comments.

### "Where did a body say Y?"
Search the words you remember as a phrase (`mode: "words"`), then without quotes or by meaning if nothing comes
back; filter by `body` or `sources` when the user names the body. Confirm the paragraph with `read_around`.

### Going deeper in one system
For work inside one system, the specialized tools go further: the citation graph of the European Court
(`echr-research` skill, HUDOC Researcher), the citation check and findings of the African system
(`african-charter-research`), the UN treaty bodies (`un-human-rights-research`, `un-citation-check`), the
recommendations to States (`uhri-plus`), the votes on resolutions (`hrc-voting`) and the drafting history of
the UDHR and the Covenants (`travaux-research`). Use them when they are installed.

## Answer format

- Lead with the answer, then the authorities, grouped by system or by kind of source.
- Every quotation in quotation marks, followed by the `citation` exactly as the result gives it.
- End with the `official` links of the documents relied on and, where relevant, one line on limits (machine
  translation, a party's submission, coverage dates from `list_sources`).
