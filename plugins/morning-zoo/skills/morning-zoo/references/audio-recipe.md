# Audio recipe

Proven on a real 3 minute 35 second episode in November 2026: 41 voice lines, two voices, four sound effects, ElevenLabs v4. Follow the steps in order.

## What it costs

- Voice lines cost about 1 credit per character on the v4 model. A standard show is about 2,650 credits of voice.
- Sound effects cost 5 to 15 credits each.
- Joining the clips costs about 100 credits of sandbox time.
- A standard show is about 2,800 credits all in. A short show is about 1,800.
- A transcript to check the result costs about 1,200 credits for a standard show. Do not make one unless the user asks.

Read the account's usage before step 1 and after step 7, and report the difference.

## Steps

1. **Split the script.** Run `scripts/split_script.py` on the script, or apply its rules by hand. The result is an ordered list: voice lines named `NN_v.mp3` and sound effects named `NN_s.mp3`, where NN is the position in the show. A cue that repeats (the sting) is made once and reused.
2. **Make one flow** named for the episode.
3. **Make the voice nodes.** One node per voice line, on the speech model named on the show card (default: the newest ElevenLabs model that performs square-bracket tags), with that speaker's voice id.
   The fast way: add one node for each speaker, copy the pair until there are enough nodes for each speaker, then set every node's text and label in one batch update. Label each node with its number and speaker, for example "07 MAYA".
4. **Make the sound effect nodes**, one per distinct cue, with the length from `show-format.md` and prompt influence 0.5. Describe the sound in plain words, for example "Short three-note FM radio station jingle sting, bright brass and synth, clean ending".
5. **Price it, then run it.** Ask for an estimate on the first batch of nodes. If it matches the figures above, run every node with **the number of takes set to 1**. Left alone, a voice node makes 2 takes and an effect node makes 4, and every take is charged. The run tool takes 20 nodes at a time.
6. **Do not poll every clip.** The status of a 20-clip batch is a very long reply. Wait a minute, then go to step 7. Copying a clip that is not finished fails and names the clip.
7. **Join in the sandbox.**
   - Bring the nodes in 20 at a time, each named with its file name from step 1, with the command `mkdir -p /workspace/clips && cp /workspace/in/* /workspace/clips/ && ls /workspace/clips | wc -l`. Keep the same session each time so the files stay.
   - For a reused cue, copy the file in the sandbox, for example `cp /workspace/clips/01_s.mp3 /workspace/clips/46_s.mp3`.
   - Run the whole text of `scripts/join_episode.sh` as the command, with `TITLE`, `ARTIST` and `OUTNAME` set on the first line. It prints each clip's length and writes one MP3, which appears on the flow as a new node.
   - Check the printout: the clip count matches the list, no clip is under 0.3 seconds, and the total length is near the target.
8. **Deliver** the link to that node. It opens with a player and a download button.

## Known traps

- **Takes.** Forgetting to set takes to 1 doubles the voice cost and quadruples the effects.
- **Retrying.** A generation that has started is charged. Never start it again because the reply was slow.
- **Clipping.** The join script saves the mix as float audio before the limiter runs. Do not change that; saving as 16-bit first clips the loud parts.
- **Two voices in one node.** One node speaks in one voice. Dialogue needs one node per line.
- **Models without tags.** The Flash, Turbo and Multilingual v2 models read square-bracket tags aloud as words. If the card names one of those, strip the tags from every line first.
- **Saving the file elsewhere.** The episode stays in the user's ElevenLabs account. Offer the play link. Download it for the user only if they ask and this app is able to.
