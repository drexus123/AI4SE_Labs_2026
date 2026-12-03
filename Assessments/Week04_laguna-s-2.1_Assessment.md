# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a 4-node LangGraph state machine (extract, normalize, review, finalize) using three distinct default OpenAI models (gpt-4o-mini, gpt-5-mini, gpt-5.4-nano) and a deterministic finalize node. A review→normalize feedback loop, capped by an iteration counter, satisfies the feedback requirement. All 5 ANS and all 9 OS requirements are addressed across the schema, node prompts, and the rendered Markdown output. Minor gaps do not break any spec: the design report mentions a fourth configurable model slot as unnecessary, and the prompts hard-code "20 files" rather than deriving the count dynamically, but each spec is covered by some network element. The generated output contains unique REQ-###-HASH IDs, per-requirement sources, MoSCoW priorities with an explained scale, and a separate Discarded/Blacklisted section.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `requirements_network.py:101-127` (`extract_node`), `:130-160` (`normalize_node`), `:163-183` (`review_node`) — Each node builds a `ChatOpenAI` via `_model(...)`, wraps it with `llm.with_structured_output(...)`, and calls `.invoke(...)`; three distinct LLM-invoking graph nodes.

**ANS2** - `requirements_network.py:190` (`deterministic_finalize_node`, registered as the "finalize" graph node at `:284`) — Performs stable name-based dedupe, field validation, ID assignment, and Markdown rendering using `hashlib`/`re`/file IO only, with no LLM call.

**ANS3** - `requirements_network.py:289-295` (`route_after_review` + `add_conditional_edges`) — After review, when `not review.complete and iteration < 2` it returns `"normalize"`, a conditional edge with a back edge routing the flow back to the normalize node.

**ANS4** - `requirements_network.py:102` (`gpt-4o-mini`), `:131` (`gpt-5-mini`), `:164` (`gpt-5.4-nano`) — Three distinct default model identifiers supplied to `_model(name_env, default)`; all appear in the Task_1.md allowed-model list.

**ANS5** - `requirements_network.py:25` (`from langgraph.graph import END, START, StateGraph`), `:280-297` (`build_graph`) — Imports `StateGraph`/`START`/`END` from `langgraph.graph`, adds nodes/edges and a conditional edge, then calls `graph.compile()`.

**OS1** - `requirements_network.py:190-276` (single renderer in `deterministic_finalize_node`) and `:338` (`main` writes one file) — One function assembles a single Markdown document (priority scale + requirements + discarded section) and `main` writes it to a single `output` path.

**OS2** - `requirements_network.py:254-255` (`req_id = f"REQ-{number:03d}-{digest}"`) — Each requirement receives a stable unique ID from sequential numbering plus a sha1-derived 6-char hash of the name, preventing collisions across renames.

**OS3** - `requirements_network.py:139-145` (normalize prompt: "Merge candidates only when they are genuinely semantically duplicate"), `:186-203` (finalize `_key` dedupe guard with source-set merge) — Prompts direct semantic duplicate merging and the finalize node enforces a deterministic name-based dedupe with source union.

**OS4** - `requirements_network.py:38` (`sources: list[str]` field), `:106` (extract prompt: "preserve the exact relative source filename(s)"), `:256-260` (rendered `**Derived from:** ...`) — Every `CandidateRequirement` carries a non-empty sources list that is preserved and rendered per requirement.

**OS5** - `requirements_network.py:30-33` (`name` and `explanation` fields), `:112-115` (extract prompt: "moderately detailed paragraph of roughly 2-4 sentences") — Each requirement has a short name and a paragraph-length explanation rendered in the output.

**OS6** - `requirements_network.py:34-37` (`priority: Literal["Must","Should","Could","Won't"]`), `:264-269` (output "Priority scale" section), `:259` (`**Priority:** {item.priority}`), `:117-125` (MoSCoW policy in prompt) — A MoSCoW priority field is defined, the scale is explained in the document, and each requirement renders its priority.

**OS7** - `requirements_network.py:143-144` (normalize: "Resolve wording to consistent terminology"), `:154` (normalize: "Detect contradictions"), `:170-171` (review: "Find...contradictory requirements"), `:186-203` (dedupe guard) — Prompts enforce consistent vocabulary and contradiction detection, and review explicitly scans for conflicts.

**OS8** - `requirements_network.py:105-110` (extract: "inspect ALL 20 source files", "never silently omit a source"), `:140-142` (normalize: "Preserve at least one final requirement for EACH of the 20 source filenames"), `:168-175` (review: "every one of the 20 source filenames appears"), `:205-227` (finalize coverage check that synthesizes a Won't requirement for any uncovered source) — Multiple layers guarantee every input document is represented.

**OS9** - `requirements_network.py:43` (`discarded` field in `Extraction`), `:155` (normalize prompt: "record truly contradictory, impossible, or nonsensical statements in discarded"), `:274-276` (output "Discarded or Blacklisted" section), — The generated output includes a separate discarded/blacklisted section with reasons; see `generated_requirements.md:188-190`.
