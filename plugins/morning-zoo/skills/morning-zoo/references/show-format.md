# Show format

## Cast

- **Host**: big energy, easily pleased with themself, always up for the week. Named on the show card.
- **Producer**: dry, has heard it all, keeps the host honest, reads the facts. Named on the show card.

The producer carries the information. The host reacts. Every exchange is short.

## Word budget

| Length on the card | Spoken words | Runs about |
| --- | --- | --- |
| short | 250 to 300 | 2 minutes |
| standard | 450 to 500 | 3.5 minutes |

Count only spoken words. Stay inside the budget: each character costs a credit. The figures are measured: a real 465-word show ran 3 minutes 35 seconds.

## Running order

1. **Cold open** (20 seconds). Sting, the date, the station, one gag.
2. **The Big Three** (45 seconds). The three things that matter most this week. Pick by consequence, not by order.
3. **The Calendar Crunch** (75 seconds; 40 on a short show). Monday to Sunday, one line a day, then a tease for next Monday. Empty days get one joke between them, not one each.
4. **Weather and Traffic** (15 seconds). Use a real forecast only if a tool returned one. Otherwise make the joke about the season. The traffic joke is the same every week.
5. **Word of the Week** (30 seconds; on a short show, keep it only if the word budget allows). One word tied to something on this week's calendar, defined the way a tired dictionary would.
6. **Sign-off** (15 seconds). The producer repeats the Big Three in one line. The host says the sign-off from the show card. The credit line if the card keeps it. Sting out.

## Tone

- Morning zoo: fast banter, air horns, one real laugh a segment. Never mean, never about a person's looks, health, money or job security.
- Every joke still carries a real date, time or thing to do. A listener who only half listens should still know their week.
- The producer deflates anything that sounds too grand. The host recovers at once.
- Running bits make it a show. Keep two or three and reuse them every week, for example: a deadline that lands on a Thursday "always slides to Friday"; anything already seen gets "a hall pass"; the freeway "is a parking lot and always will be". Write new ones that fit the user and add them to the card.

## Script layout

The layout is strict, because `scripts/split_script.py` reads it.

- A spoken line is `NAME: words`, with the name in capitals. One speaker per line.
- A sound cue on its own line is `[STING]`, `[STING out]` or `[SFX: what it is]`.
- A sound cue inside a line is `[SFX: what it is]`. The line is cut in two around it.
- A delivery tag sits at the start of a line in square brackets: `[excited]`, `[laughs]`, `[sarcastic]`, `[whispers]`, `[deep voice]`, `[sighs]`. Use at most one line in six. Describe how the line is spoken, not what the speaker does. Plain words, no hyphens.
- Any other bracketed line is a note to the producer and is never voiced.
- Headings and blank lines are ignored.

## Sound cues

Keep to this kit unless the user asks for more. Each one is made once per episode and reused.

| Cue | Where | Length |
| --- | --- | --- |
| sting | first thing and last thing | 3 seconds |
| air horn | once, in the cold open | 1.5 seconds |
| heavy old book creaks open | before Word of the Week | 2.5 seconds |

Write numbers and times the way the user would say them out loud ("eight thirty", "the seventh"). Leave names as they are spelled.
