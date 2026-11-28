---
name: morning-zoo
description: >
  Turn the user's week into a short two-voice morning radio show. Use when the user says
  "set up my morning zoo", "make this week's zoo", "make my morning show", "make this week's episode",
  "change my show", or asks for a radio-style audio rundown of their calendar or week ahead.
  Covers first-time setup (connectors, cast, voices), writing the script from the calendar,
  voicing it with the ElevenLabs connector, and scheduling the weekly run.
metadata:
  version: "0.1.1"
  author: "Wes Tidwell"
---

# Morning Zoo

Make a 2 to 4 minute morning-radio show about the user's own week: a big-energy host, a dry producer,
sound effects, and every joke tied to a real date or thing to do. The script comes from the user's
calendar. The audio comes from the ElevenLabs connector.

There are three jobs. Work out which one the user wants, then follow that section.

- **Set up** ("set up my morning zoo"): first run. Do Section A.
- **Make an episode** ("make this week's zoo", or a scheduled run): do Section B.
- **Change the show** ("change my host", "drop the credit", "make it shorter"): edit the show card, show the new card, done.

## What must be connected

1. **A calendar connector** (Google Calendar, Microsoft 365 or Outlook, or any other that can list events for a date range).
2. **The ElevenLabs connector**, with its creative tools: list voices, create a flow, add and copy nodes, update nodes in a batch, run nodes, read account usage, and run a sandbox command. Tool names change over time, so go by each tool's description.

If either is missing, do not carry on with made-up data. Look the connector up in the connector directory, show the user the connect card if this app can, and stop until it is connected. Say in one line which one is missing and why the show needs it.

## The show card

The show card is the user's settings. It is a short block of plain text. Keep it in the conversation, save it as `morning-zoo-show-card.md` when file tools are available, and put it inside the prompt of any scheduled task so a later run has it. The template is `assets/show-card-template.md`.

When Section B starts without a card: look for `morning-zoo-show-card.md`, then ask the user to paste the card, then offer Section A.

## Section A: Set up

Tell the user in one line what is about to happen, then:

1. **Check the two connectors** as above.
2. **Ask for the show's basics in one go**, each with a default the user can accept by saying "defaults":
   station name (default: the user's first name plus "FM"), host name (default: the user's first name),
   producer name and manner (default: Pip, dry, has heard it all), length (short, about 2 minutes, or standard, about 3.5),
   and the day and time the show should be waiting (default: Monday, 5:30 AM).
   Also say: "The free show ends with a two-second credit, 'Made on Volundr FM'. Keep it or drop it?" Default is keep.
3. **Pick the voices.** Search the ElevenLabs voice list with two or three plain words at a time. A long phrase such as "dry wry radio presenter" returns nothing. For the host, try "energetic radio host", then "radio DJ". For the producer, try "radio presenter", then "sarcastic", then "news presenter". If a search comes back empty, shorten it and search again. Pick two voices that are easy to tell apart: a different gender or a different accent. Offer the best two of each by name with one line on how each sounds. The user picks, or says "you pick". Write the names and the voice ids into the show card. A voice id only ever comes from the voice list or from the user.
4. **Say what the first episode will cost** before spending anything: read the account's credits, then use the cost figures in `references/audio-recipe.md`. If the credits are short, say so and stop. Never buy credits or change a plan.
5. **Make the pilot episode** with Section B. On a first run, always show the script and wait for a yes before voicing it.
6. **Hand over the show card**, then offer the weekly run. If this app has a scheduling tool and the user says yes, create one weekly task for the day and time on the card. Its prompt must stand alone: "Use the morning-zoo skill to make this week's episode. No questions. Show card:" followed by the whole card. If there is no scheduling tool, tell the user to say "make this week's zoo" whenever they want one.

## Section B: Make an episode

1. **Gather.** Read the next 7 days from the calendar, plus the Monday after for the tease. Add anything the user typed in this conversation about their week.
2. **Filter.** Apply `references/privacy-filter.md`. The script is sent to ElevenLabs to be voiced, so the filter decides what leaves the user's account.
3. **Write.** Follow `references/show-format.md` for the running order, the word budget, the script layout and the tone. `assets/sample-script.md` is a full example. Save the script as "Episode N - [date] - script".
4. **Review.** If the card says `review: on`, or this is one of the first three episodes, show the script and wait for a yes. On a scheduled run with `review: on`, deliver the script only and say it is waiting for a yes.
5. **Voice and join.** Follow `references/audio-recipe.md` exactly. It is a proven sequence, and the order and the settings matter for cost.
6. **Deliver.** Give the play link to the finished episode, its length, the credits it used (usage after minus usage before), and the script. Say plainly that Claude cannot hear the result, so the user's ears are the final check.

## Rules that always apply

- **Money.** Price a paid step before running it. One take per clip. Never run a generation a second time because it seems slow; a second run is a second charge. If one clip fails, run that one node again, once.
- **Privacy.** Nothing outside the filter goes into a script. When unsure about an item, leave it out and list it for the user under "left out".
- **Honesty.** Every date, time and name in the script comes from the calendar or the user. Jokes are invented; facts are not. If the week is empty, say so on air and make a short show.
- **Unattended runs.** Ask nothing. Take the most sensible reading, say at the top which reading it was, and finish. Stop without spending only when credits are short or a connector is missing, and say which.
- **The credit line.** When the card says `credit: keep`, the producer's last line before the closing sting is "Made on Volundr FM." When it says `credit: drop`, leave it out. Never add any other promotion.

## Files in this skill

- `references/show-format.md`: running order, word budget, script layout, tone, sound cues.
- `references/privacy-filter.md`: what may go into a script.
- `references/audio-recipe.md`: the ElevenLabs steps, costs and known traps.
- `scripts/split_script.py`: turns a script into the ordered clip list. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/split_script.py script.txt`. With no shell, apply the same rules by hand.
- `scripts/join_episode.sh`: joins the clips into one MP3 inside the ElevenLabs sandbox.
- `assets/sample-script.md` and `assets/show-card-template.md`.
