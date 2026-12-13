# GET 303 edition: structure and plan

Written before any writing. Every rule here is a reason v2 failed, turned into a
requirement. Nothing is optional.

## The principle

The deck is the lesson. The document follows the deck's own teaching order,
slide by slide, and every slide is reachable in the table of contents. Chapter
structure comes from the deck's own week boundaries, not from a book outline.
Nothing is removed to shorten. The page count is whatever the material needs.

## The order the reader moves through

Front matter:

1. How to study this document. One page: what each week looks like, what the
   labels mean, what the exam focus is, and that the plain-English notes are
   additions.
2. Contents. Every slide gets an entry, named by the deck's own title, so the
   reader can jump to Built-in function of the market without guessing.

For each of the 13 weeks, in this fixed order:

1. Week opener. One block, three lines: what the week covers, how it builds on
   the previous week, and what the week's exam focus expects of the reader. This
   is the bridge that was missing in v2.
2. Each slide of that week, in deck order, as its own numbered section carrying
   the deck's title. Inside every slide section:
   - The slide's own label headings, kept exactly (DEFINITION, AREAS OF
     APPLICATION, CORE RELATIONSHIP, DATA AND ASSUMPTIONS, EVIDENCE / DATA,
     CASE STUDY, INTERPRETATION AND USE, and so on).
   - The slide's sentences in the slide's order, complete. Numbered steps stay
     numbered, bullets stay bullets, tables stay tables with every cell.
   - The source chart, unchanged, where the slide has one.
   - Then, and only then, the plain-English note for that slide, labelled.
   - A closing line naming the question the slide leaves open, so the next
     section has a reason to exist.
3. Week exam focus: the week's questions, verbatim, with their marks, then the
   worked answer for each, then the marking focus line.
4. Week summary: what the reader must be able to do, stated as actions, taken
   only from that week's exam foci.

After the 13 weeks:

- Reference material: sources and reference-use conventions from the deck's
  final two slides.
- Formula index: every formula the deck uses, with the question each answers.

## What v2 did and must not repeat

| v2 behaviour | Required behaviour |
|---|---|
| Rewrote the opening as a defensive paragraph about lengths and conventions | Front matter tells the reader how to use the document and nothing about editing |
| Chapter headings invented (Introduction to Engineering Economics) | Weeks keep the deck's own theme names and the deck's week number |
| Slides merged and retitled (Four slides collapsed into Feasibility before economic selection) | One section per slide, the deck's title, the slide number visible |
| Label headings deleted | Label headings kept verbatim as subheadings |
| Tables flattened into prose | Tables rebuilt cell by cell |
| Numbered steps dissolved into sentences | Steps remain an ordered list |
| Exam questions left in v1 wording, marks half lost | Questions verbatim with marks, then answers, then the marking focus |
| Case-study and evidence blocks dropped | Kept with their labels |
| Content trimmed for a 41-page target | No target. Content decides length |
| Plain-English notes unlabelled and inline | Labelled, after the source text, never inside it |
| Figures redrawn | Original images, caption states the figure number and what it shows, no provenance commentary |
| Sections jump from one idea to the next | Every section ends on the open question that the next section answers |

## Two streams, one document

Source text is plain, as the lecturer wrote it. Additions are visually
subordinate: smaller, indented, labelled In plain terms. A reader who wants the
lecture reads the plain text. A reader who needs help reads the note. The two
never blur.

## Bridges, written for every week

| Week | Opens by connecting from | Closes on |
|---|---|---|
| 1 | Nothing yet: states the subject and why choices exist | What makes an option comparable |
| 2 | Week 1 compared options; this week asks what opportunity and markets mean for that comparison | What a price actually tells you |
| 3 | Week 2 handled prices and profit; this week takes cost apart | Which costs count in a decision |
| 4 | Costs are amounts; this week gives them dates | Why timing changes the value |
| 5 | Week 4 gave timing meaning; this week gives it a price | How money grows over time |
| 6 | Week 5 built the growth factors; this week turns them around | How to move money to today |
| 7 | Week 6 can value a dated flow; this week judges an investment | When to accept or reject |
| 8 | Week 7 judged one project; this week judges it against others | How alternatives are compared fairly |
| 9 | Week 8 compared life cycles; this week asks the short-run operating question | What output must be sold to avoid loss |
| 10 | Week 9 asked about a period; this week asks about recovery and return | How quickly money comes back |
| 11 | Weeks 9 and 10 used capital; this week accounts for its wearing out | When to replace an asset |
| 12 | Week 11 valued money in constant terms; this week adds changing prices | What inflation and risk do to a decision |
| 13 | The previous twelve weeks are one toolkit; this week assembles it | How to present a recommendation |

## Acceptance, checked by script not by opinion

1. Every slide number appears as a section mark, 1 to 81.
2. Every content paragraph of the deck appears in the PDF, wrapped or not, with
   at most the typographic normalisations listed below.
3. Every label heading from the deck appears as a subheading.
4. Every deck table appears as a table with the same cells.
5. All 52 questions appear with their marks; all marking-focus lines appear.
6. Every week has an opener and a summary.
7. All 13 charts appear as the original images, hash checked.
8. No process commentary anywhere in the PDF text.

Typographic normalisations permitted: naira sign as NGN, long dashes as short,
exponents set as mathematics, spacing of multiplication, and the deck's own
hyphenated compound terms unchanged.

## Effort and order of work

1. Write the front matter and the week openers and summaries first. They are the
   spine, so they must exist before sections hang off them.
2. Rewrite the generator to emit one section per slide with labels, steps,
   tables and charts, in deck order.
3. Run the coverage check until it reports zero missing items, zero missing
   labels, zero missing tables, zero missing questions.
4. Render the review pages: week 1 in full, one chart-heavy week, one
   calculation-heavy week, the contents, the front matter.
5. Owner reads those pages. Then the full build, the full render, and the
   release.

## What changed from v2's plan

The checkpoint loop with a short prototype is kept for the mechanics. The
content rule is replaced: no summary anywhere in the body, no page target, no
chapter design of my own. The deck decides the structure.