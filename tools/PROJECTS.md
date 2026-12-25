# Featured project refresh

The profile keeps a curated project selection in `refresh_projects.py` as GitHub
repository IDs. Every day, and when the **Refresh featured projects** workflow
is run manually, it fetches each public repository's current name, description
and primary language. It regenerates the light and dark cards and their links and
alt text in `README.md`. Repository IDs preserve the selection across renames.
Updates happen only when GitHub's repository metadata changes; this does not
summarize README changes, releases or individual commits. The bio, highlights
and project selection remain manual. Changes can take until the next scheduled
run, and GitHub may delay scheduled workflows.

Run it locally with `GITHUB_TOKEN=... python3 tools/refresh_projects.py` (the
token is optional but increases API rate limits). To change the selection, edit
`PROJECT_IDS`; IDs can be found with `gh api repos/OWNER/NAME --jq .id`. The
refresh stops on API errors or if a repository is no longer public or owned by
the profile owner. Review the failed workflow and update the selection as needed.
The workflow needs Actions to have permission to write repository contents and
the default branch to allow its push. A concurrent push can make the workflow
push fail safely; rerun it to apply the latest metadata.
