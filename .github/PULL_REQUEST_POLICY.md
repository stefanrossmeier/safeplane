# Pull request policy

Open a pull request for changes to the default branch. The
`pr-policy/ai-disclosure` check requires one line in the PR description:

- `AI disclosure: Human-only` if no AI contributed.
- `AI disclosure: Codex drafted the changes and checked the tests.` Replace the
  example with what AI did, including any AI-assisted changes to a human PR.

The workflow applies `ai-generated` when you disclose AI work or when it
recognizes AI provenance from a branch prefix, account, commit author,
co-author trailer, or existing label. A PR with AI provenance needs a description
of the AI contribution to pass. Other labels are preserved.

GitHub can verify the declaration and compare it with visible signals. Authors
are responsible for disclosing AI assistance that GitHub cannot see. If AI
contributes after a PR is opened, update the declaration before merging.
