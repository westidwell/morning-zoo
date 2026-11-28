# Contributing

Thanks for helping. Three kinds of help are especially welcome:

- **Trouble reports.** Where setup or an episode tripped: which calendar connector, which ElevenLabs plan, and what Claude said. Leave your calendar details out of the issue.
- **Show writing.** Better segments, running bits and sound cues for `references/show-format.md`, or another full sample script made from a made-up week.
- **Bug fixes** in the two scripts, and fixes to the steps in `references/audio-recipe.md` when ElevenLabs changes a tool.

Features listed in [PRO.md](PRO.md) are reserved for the Pro edition, so pull requests that add them will be closed with a pointer to PRO.md.

## Before you open a pull request

```sh
sh tests/run.sh        # the splitter, the plugin layout and the joiner must pass
sh tools/package.sh    # rebuilds dist/morning-zoo.plugin from plugins/morning-zoo
```

Keep three promises the plugin makes to its users: nothing goes into a script that the privacy filter keeps out, nothing is voiced before its cost is stated, and the plugin never sends anything to a server of its own. Never put a real person's calendar in a sample.
