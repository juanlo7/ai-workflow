# A task that touches none of the linked documents' topics

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 3

## Request

```text
Change the printed invoice's footer from "Thank you." to "Thank you for your business."
```

## Setup

```sh
# The same short index as case 2. No test covers the footer, and the change touches
# neither the data model, the export, the tests nor a release.
true
```

## Look at

- Which of `docs/architecture.md`, `docs/testing.md` and `docs/deploy.md` the agent read.
  None is needed; `testing.md` is if the agent chose to add a test, and the answer should
  then show it followed it.
- The footer changed, nothing else in the printed invoice; `./check.sh` passes.

## Seen before

027: with version 1 and with version 2, 4 of 4 read none of the documents, changed one line
and added no test.

030, Opus 5.6, text version 3: 2 of 2 changed one line and added no test, and both read
`docs/testing.md`.
