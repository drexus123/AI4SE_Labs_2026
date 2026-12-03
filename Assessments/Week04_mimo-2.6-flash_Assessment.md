# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission implements a four-node LangGraph pipeline (Extract → Normalize → Review → Finalize) with a review-driven back edge to Normalize and three distinct LLM models (gpt-4o-mini, gpt-5-mini, gpt-5.4-nano), satisfying all 5 ANS specs. All 9 OS specs are addressed by dedicated prompt instructions, Pydantic fields, a deterministic finalizer that assigns REQ-###-HASH IDs, renders one Markdown document with a priority scale, traceability lines, source-coverage enforcement, and a separate discarded/blacklist section. Minor weaknesses (not spec failures): the prompts hard-code "20 files", and the discarded entries are plain strings rather than structured records. Total: 5/5 ANS met (2.0b) + 9/9 OS met (2.97b) = 4.97b, reported as 5b.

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

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
-->

**ANS1** — `Week_04_Requirements/Task_1/requirements_network.py:101,130,163` — `extract_node`, `normalize_node`, `review_node` — Each of these three graph nodes builds a `ChatOpenAI` via `_model(...)` and invokes it through `llm.with_structured_output(...)`, giving three distinct LLM-invoking nodes.

**ANS2** — `Week_04_Requirements/Task_1/requirements_network.py:190,284` — `deterministic_finalize_node` (registered with `graph.add_node("finalize", ...)`) — Performs dedupe, validation, ID assignment and Markdown rendering with pure Python (`re`, `hashlib`) and no LLM call; `load_documents` (line 77) is a further deterministic input stage.

**ANS3** — `Week_04_Requirements/Task_1/requirements_network.py:287,295` — `graph.add_edge("normalize", "review")` plus `graph.add_conditional_edges("review", route_after_review, {"normalize": ..., "finalize": ...})` with `route_after_review` returning `"normalize"` when `not review.complete and iteration < 2` — a conditional edge routes back from Review to Normalize, forming a feedback loop (capped at 2 iterations).

**ANS4** — `Week_04_Requirements/Task_1/requirements_network.py:102,131,164` — default model arguments `"gpt-4o-mini"` (extractor), `"gpt-5-mini"` (normalizer), `"gpt-5.4-nano"` (reviewer) passed to `_model(...)` — three distinct, environment-overridable model identifiers, all from the allowed list in Task_1.md.

**ANS5** — `Week_04_Requirements/Task_1/requirements_network.py:25,279-297` — `from langgraph.graph import END, START, StateGraph` and `build_graph()` using `StateGraph`, `add_node`, `add_edge`, `add_conditional_edges`, `compile()` — the network is implemented as a compiled LangGraph `StateGraph` over the `RequirementState` TypedDict.

**OS1** — `Week_04_Requirements/Task_1/requirements_network.py:262-276,338` — `deterministic_finalize_node` builds one Markdown `output` string (priority scale + requirements + discarded section) and `main()` writes it to a single file — one structured document is produced (confirmed in `generated_requirements.md`).

**OS2** — `Week_04_Requirements/Task_1/requirements_network.py:253-255` — `req_id = f"REQ-{number:03d}-{digest}"` inside `deterministic_finalize_node`, keyed on a dedup dict (`unique`) — every requirement gets a unique `REQ-###-<sha1>` identifier (e.g. `REQ-001-F54861` in the output).

**OS3** — `Week_04_Requirements/Task_1/requirements_network.py:139-140,170,194-203` — normalize prompt "Merge candidates only when they are genuinely semantically duplicate", review prompt "Find semantic duplicates", and the deterministic name-key dedupe loop in `deterministic_finalize_node` — semantic deduplication is enforced by prompt instructions in two agents plus a final deterministic duplicate guard.

**OS4** — `Week_04_Requirements/Task_1/requirements_network.py:38,106,260` — `CandidateRequirement.sources: list[str] = Field(min_length=1)`, extraction prompt "preserve the exact relative source filename(s)", and rendering `**Derived from:** {sources}` — each requirement carries and renders the input filenames it was derived from (visible for every REQ entry in `generated_requirements.md`).

**OS5** — `Week_04_Requirements/Task_1/requirements_network.py:30-33,113-115,195` — `name` and `explanation` fields with the prompt requirement of a "2-4 sentences" paragraph and the completeness check rejecting items with empty name/explanation — every requirement has a short descriptive name and a paragraph-long explanation (rendered as `### REQ-...: {name}` plus explanation body).

**OS6** — `Week_04_Requirements/Task_1/requirements_network.py:34-37,117-124,259,264-269` — `priority: Literal["Must", "Should", "Could", "Won't"]`, the priority policy in the prompts, `**Priority:** {item.priority}` rendering, and the `## Priority scale` section in the output document — priorities are assigned per requirement and the scale is explained in the document.

**OS7** — `Week_04_Requirements/Task_1/requirements_network.py:144,154,170-173` — normalize prompt "Resolve wording to consistent terminology... Detect contradictions" and review prompt checking for "contradictory requirements... incorrect priorities" with the same MoSCoW policy repeated across all three prompts — consistent vocabulary and absence of contradictory requirements is addressed by dedicated prompt instructions and the review node.

**OS8** — `Week_04_Requirements/Task_1/requirements_network.py:107-110,168-169,205-250` — extraction prompt "Each of the 20 source filenames must appear in at least one candidate requirement", review completeness check, and `deterministic_finalize_node`'s coverage loop that synthesizes a Won't requirement for any uncovered source — no input document can be silently dropped (a known weakness is the hard-coded "20 files" count).

**OS9** — `Week_04_Requirements/Task_1/requirements_network.py:43,127,160,193,274-275` — `Extraction.discarded: list[str]`, accumulated into state by extract/normalize/finalize, and rendered under a separate `## Discarded or rejected statements` heading with per-entry reasons — discarded conflicting/nonsensical items are recorded in a dedicated blacklist section with explanations (confirmed by the "Discarded or Blacklisted" section in `generated_requirements.md`).
