# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: okay choice; for varied alternatives, look up e.g. CoT, think tags, few-shot

## Task 2
- Awarded: 1b
- Commentary: nothing submitted, but seems to be included in Task 4; visualisations are okay, maybe some violin plots would have been nice

## Task 3
- Awarded: 1b
- Commentary: success rate over time is nice choice - it makes use of the numbers you already have

## Task 4
- Awarded: 1b
- Commentary: no dealing with statistical significance of differences between prompts (statistical tests - use parametric ones if possible/applicable, otherwise non-parametric); appreciate that the report seems to be human-written (and thought); you are right to expect more from your Copilot+Luna5.6 setting, but Luna seems to underperform like this for all students - Sol did significantly better; it is absolutely allright to go credit-awarely for these labs - grading is intentially made so that students with weaker models are not trampled by users of Claude etc.

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: the blacklist in generated document should be more structured; hard-coding '20 files' in the prompt is not a good pattern; good that you cap iterations
- Breakdown:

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
