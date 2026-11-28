# Morning Zoo

Your week as a two-voice morning radio show: a big-energy host, a dry producer, an air horn, and every joke tied to a real date on your calendar.

## Use it

1. Connect a calendar connector and the ElevenLabs connector in Claude.
2. Say **"set up my morning zoo"**. Claude asks for a station name, a cast and two voices, tells you what the first episode will cost in ElevenLabs credits, and makes a pilot.
3. Say **"make this week's zoo"** any time, or let Claude schedule it weekly.

To change anything later, say what you want: "make it shorter", "new producer voice", "drop the credit".

## Data

The plugin reads your calendar events for the next seven days through the calendar connector you chose. It writes a script from them, after a privacy filter that keeps out money, health, other people's private matters, and client names. That script, and nothing else, is sent to ElevenLabs through its connector to be turned into speech. The finished episode is stored in your own ElevenLabs account. The plugin has no server of its own and sends nothing to its author.

## Cost

A standard 3.5 minute episode uses about 2,800 ElevenLabs credits. A short 2 minute one uses about 1,800. Claude tells you the cost before it spends anything and makes one take.
