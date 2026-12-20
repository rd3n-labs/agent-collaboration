# Agent Collaboration

A file-based workflow for evidence, drafting and independent review with a local handoff checker.

[RD3N Labs](https://github.com/rd3n-labs) · Python 3.10+ · Standard library only

## Try it

From a terminal with Git and Python installed, run these commands.

```sh
git clone https://github.com/rd3n-labs/agent-collaboration.git
cd agent-collaboration
python review.py examples
```

## How to read the result

This is a handoff protocol and a local checker. Bring your own agents or human reviewers. Start with the [three example files](examples/) and the [role instructions](SKILL.md).

Edit a line of draft.md and run the command again. A changed draft or evidence map requires another review. The command prints both hashes. After reviewing the new content, update the entries and hashes in review.json. Each nonblank draft line must appear verbatim in order with a source and a decision.

Exit 0 means the handoff is structurally complete. Exit 1 flags unresolved items. The checker does not verify identities, truth, independence or permissions. It cannot start agents or approve a release.

## Tests

```sh
python -m unittest discover -v
```

## Contributing

[Open an issue](https://github.com/rd3n-labs/agent-collaboration/issues) with a small fictional input, the expected result and the actual result. Leave private documents and customer information out of reports.
