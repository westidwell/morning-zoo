# Morning Zoo

**Your week, as a morning radio show.** A big-energy host and a dry producer run through your next seven days: the three things that matter, one line a day, the weather, a word of the week. Claude writes it from your calendar. ElevenLabs voices it. It runs two to four minutes and it is waiting for you Monday morning.

<!-- Sample audio goes here once the repo is public: one made-up episode, about 2 minutes. -->

## What it sounds like

From the sample episode (a made-up week for a made-up person):

> **PIP:** Number one. The dentist, Tuesday at four. You moved it twice. It is not moving again.
> **MAYA:** I'm going. I've flossed for three days straight.
> **PIP:** Number two. The team offsite is Thursday, all day. Slides are due Wednesday night.
> **MAYA:** The slides are basically done.
> **PIP:** The slides are a title page.

The whole script is in [`sample-script.md`](plugins/morning-zoo/skills/morning-zoo/assets/sample-script.md).

## What you need

- **Claude** on a plan that can add plugins and connectors.
- **A calendar connector** in Claude: Google Calendar, Microsoft 365, or any other that lists your events.
- **The ElevenLabs connector** in Claude, and an ElevenLabs account with credits.

## Set it up

1. **Add the plugin.** In Claude, open **Customize > Plugins > Add**. Then either choose **Add marketplace** and paste this repository's address, or choose **Upload plugin** and pick [`dist/morning-zoo.plugin`](dist/morning-zoo.plugin) after downloading it. Anthropic's steps are in [Install plugins](https://claude.com/docs/plugins/overview).
2. **Say "set up my morning zoo".** Claude checks your two connectors and shows a connect button for any that are missing. Then it asks for a station name, your host and producer, and two voices.
3. **Say yes to the pilot.** Claude tells you what the first episode costs, shows you the script, and makes it on your yes. After that, say "make this week's zoo" any time, or let Claude schedule it weekly.

## What it costs

The plugin is free. The voices use your own ElevenLabs credits:

| Show | Length | Credits per episode |
| --- | --- | --- |
| Short | about 2 minutes | about 1,800 |
| Standard | about 3.5 minutes | about 2,800 |

A weekly standard show uses about 12,000 credits a month. See [ElevenLabs pricing](https://elevenlabs.io/pricing) for what your plan includes. Claude prices each episode before it spends anything, makes one take, and never buys credits.

## What leaves your account

- Claude reads your next seven days through the calendar connector you picked.
- A privacy filter runs before the script is written: no money, no health details, no other people's private matters, no client names, no addresses or links. The rules are in [`privacy-filter.md`](plugins/morning-zoo/skills/morning-zoo/references/privacy-filter.md), and you can add your own "never mention" list.
- The script, and only the script, goes to ElevenLabs to be voiced. You see it first for the first three episodes, and for as long after that as you like.
- The finished episode lives in your own ElevenLabs account. This plugin has no server and sends nothing to its author.

## Free vs Pro

| | Free (this repo) | Pro (not open yet) |
| --- | --- | --- |
| Weekly show from your calendar | Yes | Yes |
| Two voices, sound effects, your own cast and station | Yes | Yes |
| Privacy filter and script review | Yes | Yes |
| Ends with a two-second "Made on Volundr FM" credit | Yes, and you can drop it | No credit |
| A short break at the top of every work hour | | Yes |
| More than the calendar: inbox, task list, job board | | Yes |
| A show per team or crew | | Yes |
| Your own voice as the host | | Yes |

See [PRO.md](PRO.md).

## How it works

The plugin is one skill: plain-text instructions that Claude follows, plus two small scripts.

1. **Gather** the week from your calendar.
2. **Filter** it.
3. **Write** the script in a fixed running order with a word budget.
4. **Voice** it: one ElevenLabs clip per spoken line, one take each, plus three sound effects.
5. **Join** the clips into one MP3: trim, level, short gaps, light compression, about -16 LUFS.
6. **Deliver** a play link, the length, and the credits used.

The exact steps, the costs and the traps are in [`audio-recipe.md`](plugins/morning-zoo/skills/morning-zoo/references/audio-recipe.md).

## Status

Version 0.1.1. The audio steps are proven: they made a real 3 minute 35 second episode in November 2026, and a transcript of the result matched the script word for word. The voice search words in the setup were checked against the live ElevenLabs voice list. The guided setup as a whole is new and has not been run by outside users yet. It was built and tested on an ElevenLabs Creator plan; smaller plans are untested. If it trips, [open an issue](../../issues) and say where.

## Test

Needs Python 3 and ffmpeg. The join test also needs `numpy`, `soundfile`, `librosa` and `pyloudnorm`, and skips itself without them.

```sh
sh tests/run.sh
```

## License

MIT. A Volundr freebie: [getvolundr.com](https://getvolundr.com)
