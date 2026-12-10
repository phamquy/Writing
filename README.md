# Writing

Source for my GitBook pages. Each top-level folder is one GitBook space, synced through Git Sync with that folder as its project directory, so the folder names must not change without repointing the space in GitBook.

## Spaces

| Folder | What is in it |
| --- | --- |
| [EverythingDistributed](EverythingDistributed/README.md) | Distributed systems: foundations (consistency, ordering, transactions), resilience, streaming and message brokers |
| [SystemDesign](SystemDesign/README.md) | Design principles, building blocks, storage internals, ad tech and RTB case studies, testing and cost |
| [AI_ML](AI_ML/README.md) | A2A protocol, agents, LLMs |
| [Programming](Programming/README.md) | Concurrency, Python, Rust, Java, compilers and LLVM, quantum computing |
| [swiftvn](swiftvn/README.md) | Swift language guide in Vietnamese |

[drafts](drafts/README.md) holds unpublished work and is not synced to GitBook.

## Conventions

* Inside a space, `README.md` is the landing page and `SUMMARY.md` is the table of contents; every published page must be listed in `SUMMARY.md`.
* Each `##` group in `SUMMARY.md` has its own folder, and a page lives in the folder of its group.
* File names are lowercase words joined by hyphens, with no `+`, spaces, or trailing dots.
* Moving or renaming a published page changes its public URL.
