# Working on Sourdough itself

This is for changing the starter that everyone downloads, not for building your own tools.

- **Nothing personal goes in.** No keys, names, addresses, account details, private links or finished tools.
  Check the changes, and `git status`, before every commit.
- **Don't add people's tools.** Everyone's copy is meant to be different. Tools travel as setup files, so this stays a
  small starter instead of a collection.
- **Keep it light.** Extra rules and limits belong in people's own copies and setup files, not here.
- **Keep it small.** `CLAUDE.md` is read in every session. Put details in a skill or a recipe.
- **Other AIs** use `AGENTS.md`, `GEMINI.md` and the short pointers in `.agents/skills/`. If you add a skill or change its
  description in `.claude/skills/`, do the same there.
- **Don't break older versions.** People switch between versions with the same `workspace/`. Add to its layout
  if you need to, but don't rename or move what's there.
- **Recipes** hold what the official documentation says today, with links and the date checked. They're directions
  for getting connected, not code.

## Release a version

`main` is what people download, so only push finished work to it.

1. Update `VERSION` and `CHANGELOG.md`. Raise the last number for fixes and the middle one for new features.
2. Commit, then tag it: `git tag v0.2.0`.
3. Push both: `git push origin main v0.2.0`.
4. Create a GitHub release from the tag, so people can download that version as a ZIP.

Never delete or move a released tag. People may be using it.
