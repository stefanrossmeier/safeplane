# Pull request policy

Describe automated contributions in the pull request with a substantive
`AI disclosure:` line. The repository workflow applies the `ai-generated`
label and reports the provenance status on the pull request's current commit.
Existing labels are preserved.

The policy reads pull request metadata through GitHub with the repository
workflow token. It applies the label and publishes a commit status from the
trusted workflow definition. Repository checks and the maintainer's merge
decision remain separate.
