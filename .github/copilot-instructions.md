# Repository guide

This repository is a set of AI4SE course assignments and supporting artifacts, not one application with a root build. Weeks progress from prompt/evaluation work (Week 03), through requirements generation (Week 04), architecture decisions (Week 05), implementation and repository RAG (Week 06), to coding-assistant dissection exercises (Week 08). Assignment prompts, reports, datasets, and generated outputs are kept beside the task they belong to.

## Build, test, and run

- There is no repository-wide build or lint command. The Python package test suite is in the cloned playground:

  ```powershell
  # Run from Week_06_Implementation\Assignments\Task_1\AI4SE_Playground\playground
  python -m unittest discover -s tests -v
  # Run one test
  python -m unittest tests.test_base.EntityTests.test_is_abstract
  ```

- The Week 06 RAG workflow runs from the repository root in order:

  ```powershell
  python Week_06_Implementation\Assignments\Task_2\chunk_repository.py
  python Week_06_Implementation\Assignments\Task_3\embed_chunks.py
  python Week_06_Implementation\Assignments\Task_4\match_embeddings.py --query "describe the task"
  python Week_06_Implementation\Assignments\Task_5\solve_tasks.py --dry-run
  ```

  Task 5's normal mode calls an OpenAI-compatible API and writes generated methods into the cloned playground. It requires `OPENAI_API_KEY`; use `--dry-run` to inspect retrieval without making API calls or changing source.

- Week 04's requirements generator has its own dependencies and API configuration. From `Week_04_Requirements\Task_1`, install `requirements.txt`, set `OPENAI_API_KEY`, then run:

  ```powershell
  python requirements_network.py --input-dir data\corpus --output generated_requirements.md
  ```

## How the work fits together

- Week 03 explores prompting and retrieval evaluation, including restaurant-query data and prediction metrics.
- Week 04's `requirements_network.py` reads `.txt` and `.eml` documents, then uses a LangGraph extract → normalize → review loop and deterministic Markdown finalization to produce requirements with source traceability.
- Week 05 captures architecture work as ADRs. Its `architecture-decision-workflow` skill defines the requirements-grounded process and ADR structure; use it for architecture/ADR tasks.
- Week 06 Task 1 is the cloned `AI4SE_Playground` Python package. Tasks 2–5 build a RAG pipeline over it: chunk source files, generate deterministic hashed TF-IDF vectors, retrieve relevant chunks, then optionally ask a model to implement a missing method. The pipeline's JSON artifacts are inputs to later tasks.
- Week 08 is assignment material about inspecting and customizing coding assistants; follow each task's requested output rather than treating it as application code.

## Repository-specific conventions

- Keep changes within the relevant assignment or nested project; there is no shared application API across all weeks.
- Python task scripts are standalone CLIs, generally use `argparse`, type annotations, and paths derived from `Path(__file__)`. Preserve their existing defaults and input/output locations.
- The Week 06 package uses Python's built-in `unittest`; tests live under its `playground\tests` directory. Run the focused test or module when changing that package.
- Preserve reproducibility in the RAG stages: chunk IDs and retrieval ordering are deterministic, and later stages expect the JSON schema produced by earlier stages.
- Whenever the user asks to create or update a report, unless they specify otherwise, read and follow `.github/instructions/Results.instructions.md`. Complete the requested report task; keep it concise, clear, and focused on relevant information while preserving explicit requirements.
- Do not hardcode API credentials. Week 04 and Week 06 Task 5 read `OPENAI_API_KEY` from the environment; Task 5 also supports `OPENAI_BASE_URL`.
