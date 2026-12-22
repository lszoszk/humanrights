---
name: african-charter-research
description: Research the African human rights system with African Charter Researcher — decisions of the African Commission on Human and Peoples' Rights, judgments, rulings, orders, advisory opinions and separate opinions of the African Court, decisions and general comments of the ACERWC, and the Commission's general comments, guidelines, concluding observations and resolutions, split into numbered paragraphs. Quote paragraphs verbatim with the communication or application number and paragraph, keep case law apart from soft law, and check citations in a draft. Use whenever the user asks about the African Charter on Human and Peoples' Rights or the African Children's Charter, a communication or application before the Commission, the Court or the ACERWC, "what does the African Commission say about…", or wants African human rights citations written or verified. Works with the African Charter Researcher MCP connector (tools named banjul_*), or without it through a bundled script that needs network access.
---

# African human rights law with African Charter Researcher

African Charter Researcher holds the documents of the African Commission on Human and Peoples' Rights (its
library), the English documents of the African Court on Human and Peoples' Rights (AJUDATA) and the documents
of the African Committee of Experts on the Rights and Welfare of the Child (ACERWC), split into their numbered
paragraphs. The tools:

| Tool | Use it to |
|---|---|
| `banjul_ask` | find the paragraphs that answer a question in plain words (meaning and words, reranked), grouped by kind of source |
| `banjul_search` | find paragraphs by exact words, phrases and field operators |
| `banjul_get_decision` | read one document: metadata, findings, the paragraphs (or a range, or the operative part), what it cites and what cites it |
| `banjul_check` | check the citations and quotations in a text against the decisions |
| `banjul_facets` | corpus size and the values the filters accept (bodies, kinds, States, articles, judges, years) |

## Access

1. If the tools above are available (the African Charter Researcher connector), use them.
2. If not, run the bundled script from this skill's folder, which calls the same public server with the same
   tool names and arguments (see "Calls" below), and prints the reply:
   `python3 scripts/mcp_call.py call banjul_ask '{"question": "Is a ban on demonstrations compatible with the Charter?"}'`
   (`python3 scripts/mcp_call.py tools` lists every tool with its arguments). It needs network access to
   `150.254.115.204`.
3. If neither works, say so and point the user to the connector address
   `https://150.254.115.204/banjul-mcp/mcp` (added as a custom connector, no sign-in) or to the website
   https://lszoszk.github.io/african-charter-researcher/. Do not answer from memory as if you had searched.

## Ground rules

1. **Quote, do not paraphrase.** Quote a body's words only from a paragraph you have read through the tools
   in this conversation, verbatim, with its paragraph number. Never write a quotation from memory.
2. **Use the citation the tool gives** (e.g. *Zimbabwe Human Rights NGO Forum v Zimbabwe*, Communication 245/02,
   African Commission on Human and Peoples' Rights, decision on the merits (2006), para 215). Do not build a
   communication or application number from memory: one case can have several decisions (admissibility, merits,
   review, reparations), so give the kind of decision and the year.
3. **Keep the weight of the sources apart**, and say which kind supports each point: decisions and judgments
   (case law) first, then separate opinions (a judge's view, not the Court's), then general comments and
   principles and guidelines, then concluding observations (addressed to one State), then resolutions (soft law
   that weighs less than decisions). `banjul_ask` returns its results in this order.
4. **Read the paragraph in its place.** A paragraph that summarises the facts or the submissions of the parties
   states what a party argued, not what the Commission or the Court found; a paragraph that retells the holding
   of a national court or of another body states that court's view. The section label a tool gives may be
   wrong, so read the paragraphs around a result with `banjul_get_decision` (`from_para`, `to_para`) before you
   attribute a view to the body. `banjul_ask` and `banjul_search` may shorten a long paragraph: quote it only
   after reading it whole with `banjul_get_decision`.
5. **Findings are a research aid.** The list of articles violated / not violated at the top of a decision (e.g.
   "violation: Charter 11 (para 167)") was read from the whole decision by a language model, with the paragraph
   each finding rests on. Before stating a finding, read that paragraph and the ones before it, or the operative
   part (`operative_only: true`). The operators `violation:` and `nonviolation:` select decisions with that
   finding, not the paragraph that states it.
6. **Scans and translations.** Many decisions were scanned and read by OCR: give the PDF page link the tool
   returns and ask the user to check the PDF before quoting. A document marked as an unofficial machine
   translation exists only in French: say so, and cite the French original.
7. **This is a research aid, not legal advice**, and the documents of the Commission, the Court and the
   Committee remain the authoritative source.

## Calls

| Tool | Arguments (example) |
|---|---|
| `banjul_ask` | `{"question": "…", "body": "Commission", "state": "Kenya", "year_from": 2010}`; only `question` is required |
| `banjul_search` | `{"query": "\"peaceful assembly\" state:Zimbabwe", "limit": 10, "offset": 0, "sort": "rel"}`; `group: "decision"` lists decisions instead of paragraphs; `sort` is `rel`, `new`, `old` or `cited` |
| `banjul_get_decision` | `{"doc_id": "ACHPR-okrigseg4rh-0", "from_para": 150, "to_para": 167}` or `{"doc_id": "…", "operative_only": true}` |
| `banjul_check` | `{"text": "…", "compare_quotes": true}` |
| `banjul_facets` | `{}` |

The `body` argument takes `"Commission"`, `"Court"` or `"Committee"` (the ACERWC); inside a `banjul_search`
query the operator is lower case: `body:commission`, `body:court`, `body:acerwc`.

## Search syntax (`banjul_search`)

All words must appear in one paragraph. `"exact phrase"`; `OR` between alternatives; `NOT word` or `-word`;
`prefix*` (at least 3 letters). Field operators: `violation:7`, `nonviolation:2`, `article:7`, `alleged:7`
(Charter articles; other instruments as `violation:ICCPR-14`), `state:Kenya` (a whole name: `state:Niger` is not
Nigeria), `case:245/02` or `case:005/2013`, `judge:"Ben Achour"` (separate opinions), `cites:155/96` or
`cites:"Robben Island"` (documents that cite a decision or guidelines), `theme:"death penalty"`, `year:2015-2020`,
`body:court` (or `commission`, `acerwc`). An empty query with filters lists the documents, newest first. Use
`banjul_facets` for the exact spelling of a State or a theme.

## Workflows

### "What does the African system say about X?"
1. `banjul_ask` with the question in plain words (filters: `body`, `state`, years). It returns sections by kind
   of source, each with the best paragraphs.
2. For the two or three most relevant decisions, read the surrounding paragraphs and the operative part with
   `banjul_get_decision`, so that you quote the body's reasoning and not a party's submission.
3. Once you know the body's own wording, search it as a phrase with `banjul_search` to find the later decisions
   that repeat it.
4. Answer with the principle, the decisions quoted with their pinpoints, the kind of each source, and the links.

### "Case law against State S on article A"
`banjul_search` with an empty or short query and `state:S violation:A` (or `nonviolation:A`, `alleged:A`), then
check each finding in the paragraph it rests on.

### "Which decisions rely on X?"
`banjul_search` with `cites:` and the communication number or the name, or `banjul_get_decision` on X, which
lists the documents that cite it with their paragraphs. Read the citing paragraph before saying how X was used.

### "Check the citations in my text"
Run `banjul_check` on the text (with `compare_quotes: true` when it contains quotations). Report every citation
as ok / check / not found / ambiguous / outside the database, with the corrected citation, and open the cited
paragraph with `banjul_get_decision` where the status is not ok. Run it on your own draft answer too.

## Answer format

- Lead with the answer, then the authorities.
- Every quotation in quotation marks, with its citation and paragraph, and the kind of source when it is not case
  law (separate opinion, general comment, concluding observations, resolution).
- End with the links to the documents relied on (website and PDF page) and, where relevant, one line on limits
  (OCR, machine translation, a finding not yet read in its paragraph, the corpus date from `banjul_facets`).
