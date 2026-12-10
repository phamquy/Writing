# Writing

Source for my GitBook site, [Engineering Notes](https://jkorp.gitbook.io/engineering-notes/). Each top-level folder is the project directory of one GitBook space. That binding is set per space in GitBook's Git Sync settings and can only be changed in the GitBook UI, so a folder must not be renamed, added or removed here without changing the space there first: a space whose folder disappears is published empty.

## Spaces

| Folder | GitBook space | What is in it |
| --- | --- | --- |
| [misc](misc/README.md) | Home (site root) | The site's landing page only |
| [EverythingDistributed](EverythingDistributed/README.md) | Everything distributed | Distributed systems: foundations (consistency, ordering, transactions), resilience, streaming and message brokers |
| [SystemDesign](SystemDesign/README.md) | System Design | Design principles, building blocks, storage internals, ad tech and RTB case studies, testing and cost |
| [Programming](Programming/README.md) | Programming | Concurrency, Python, Rust, Java, compilers and LLVM, quantum computing |
| [AI_ML](AI_ML/README.md) | AI/ML | A2A protocol, agents, LLMs |
| [InterviewPrep](InterviewPrep/README.md) | InterviewPrep | Coding interview patterns and data structures. Generated from the CodingDSA notebooks by `tools/notebooks_to_interviewprep.py`; edit the notebooks, not these pages |
| [swiftvn](swiftvn/README.md) | Swift.vn (separate site) | Swift language guide in Vietnamese |

[drafts](drafts/README.md) holds unpublished work and is not synced to GitBook.

## Conventions

* Inside a space, `README.md` is the landing page and `SUMMARY.md` is the table of contents; every published page must be listed in `SUMMARY.md`.
* Each `##` group in `SUMMARY.md` has its own folder, and a page lives in the folder of its group.
* File names are lowercase words joined by hyphens, with no `+`, spaces, or trailing dots.
* Moving or renaming a published page changes its public URL.
