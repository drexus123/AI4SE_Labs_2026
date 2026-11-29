# Repository guidance

This repository contains AI4SE course assignments and supporting artifacts, not one application. Keep changes scoped to the relevant week or task, and preserve assignment inputs and generated outputs unless the task asks to change them.

## Structure and workflows

- Week 03 covers prompting and retrieval evaluation.
- Week 04 turns `.txt` and `.eml` source documents into requirements with a LangGraph workflow.
- Week 05 contains architecture tasks and an ADR workflow skill at `Week_05_Designing\.github\skills\architecture-decision-workflow\SKILL.md`.
- Week 06 contains a Python playground and a RAG pipeline: chunk repository files, create hashed TF-IDF vectors, retrieve relevant chunks, and optionally generate a method for the cloned playground.
- Week 08 contains coding-assistant dissection assignments; follow each task's requested deliverables.

## Build and test

There is no repository-wide build or lint command. The Python package tests use `unittest`. Run them from `Week_06_Implementation\Assignments\Task_1\AI4SE_Playground\playground`:

```powershell
python -m unittest discover -s tests -v
python -m unittest tests.test_base.EntityTests.test_is_abstract
```

The Week 06 RAG scripts run from the repository root in order:

1. `python Week_06_Implementation\Assignments\Task_2\chunk_repository.py`
2. `python Week_06_Implementation\Assignments\Task_3\embed_chunks.py`
3. `python Week_06_Implementation\Assignments\Task_4\match_embeddings.py --query "describe the task"`
4. `python Week_06_Implementation\Assignments\Task_5\solve_tasks.py --dry-run`

Use `--dry-run` with Task 5 to avoid API calls and source-file changes. Its normal mode requires `OPENAI_API_KEY`.

Week 04's requirements generator has separate dependencies in `Week_04_Requirements\Task_1\requirements.txt` and requires `OPENAI_API_KEY`.

## Conventions

- Python task scripts are standalone CLIs, generally use `argparse`, type annotations, and paths derived from `Path(__file__)`; preserve their existing input and output defaults.
- Keep RAG chunk IDs, embedding formats, and retrieval ordering compatible across pipeline stages.
- For reports, follow `.github\instructions\Results.instructions.md`; keep them concise, clear, accurate, and focused on relevant evidence.
- Do not put API credentials in source files. Use environment variables such as `OPENAI_API_KEY`.
- Copilot-specific guidance is also in `.github\copilot-instructions.md`.
