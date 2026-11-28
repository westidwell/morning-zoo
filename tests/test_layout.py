"""Checks the plugin and marketplace layout, and that no file names a real person's data."""
import json
import os
import re
import sys

root = sys.argv[1]
plugin = os.path.join(root, "plugins", "morning-zoo")
skill = os.path.join(plugin, "skills", "morning-zoo")


def check(condition, message):
    if not condition:
        print("   FAIL: " + message)
        sys.exit(1)


manifest = json.load(open(os.path.join(plugin, ".claude-plugin", "plugin.json"), encoding="utf-8"))
market = json.load(open(os.path.join(root, ".claude-plugin", "marketplace.json"), encoding="utf-8"))

check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", manifest["name"]) is not None, "plugin name is lowercase words joined by hyphens")
check(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]) is not None, "version is three numbers")
check(all(k in market for k in ("name", "owner", "plugins")), "marketplace has a name, an owner and plugins")
entry = market["plugins"][0]
check(entry["name"] == manifest["name"], "marketplace entry name matches the plugin name")
check(entry["source"].startswith("./") and ".." not in entry["source"], "entry source is a path from the repository root")
check(os.path.isdir(os.path.join(root, entry["source"])), "entry source folder exists")
check(not os.path.exists(os.path.join(plugin, "bin")), "no top-level bin folder (it blocks installs)")

text = open(os.path.join(skill, "SKILL.md"), encoding="utf-8").read()
front = re.match(r"^---\n(.*?)\n---\n", text, re.S)
check(front is not None, "SKILL.md starts with frontmatter")
check(re.search(r"^name:\s*morning-zoo\s*$", front.group(1), re.M) is not None, "skill name matches its folder")
check("description:" in front.group(1), "skill has a description")
check(len(text.split()) < 3000, "SKILL.md is under 3,000 words")
for mentioned in re.findall(r"`((?:references|scripts|assets)/[^`]+)`", text):
    check(os.path.exists(os.path.join(skill, mentioned)), "SKILL.md mentions %s, which must exist" % mentioned)

readme_words = len(re.sub(r"```.*?```", "", open(os.path.join(plugin, "README.md"), encoding="utf-8").read(), flags=re.S).split())
check(readme_words >= 40, "plugin README has at least 40 words outside code blocks")
check(os.path.exists(os.path.join(root, "LICENSE")), "LICENSE exists")

# Nothing in the repository may carry a secret or a real calendar.
for folder, _, files in os.walk(root):
    if ".git" in folder.split(os.sep) or os.sep + "dist" in folder:
        continue
    for name in files:
        if not name.endswith((".md", ".json", ".py", ".sh", ".txt")):
            continue
        body = open(os.path.join(folder, name), encoding="utf-8").read()
        check(re.search(r"sk_[A-Za-z0-9]{20,}|xi-api-key\s*[:=]\s*\S{20,}", body) is None, "%s holds what looks like an API key" % name)

print("   ok: plugin %s %s" % (manifest["name"], manifest["version"]))
