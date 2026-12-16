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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: the discussion goes across various aspects, nice; cool that for each you picked 1-2 specific problem you wanted to address explicitly

## Task 2
- Awarded: 1.5b
- Commentary: ADR is nicely detailed and structured; I appreciate the tradeoff matrix; the reasoning for choosing an option should be explicitly stated - in your case, I accept that it is implied from negative reasonings why other options were not selected

## Task 3
- Awarded: 2b
- Commentary: cool that the skill sped up your process - that is the point of skills mostly, to ease yourself from having to explain a repeating task in detail every time; the missed details can be fixed by refining the skill; cool that you endorse the skill experience (or so I read it); the skill is detailed in the process yet concise in details, nice; review and revise + completion checklist are nice features of it; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 3b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 0.5b
- Commentary: for code files, AST-aware chunking would have been more fitting; good that you augment line splitting with partial chunk overlap; great that you explicitly consider also other files than .py ones while ommiting build artifacts and such; there is a tradeoff when using whitelist of extensions - you might lose important files in a different repository, however, this also partially works as a safeguard - you know exactly what files you are processing and can set safety measurements accordingly 

## Task 3
- Awarded: 1b
- Commentary: TF-IDF is okay for embedding; and embedding model (even a small one) would have been interesting; same for vector database for vector storage over plain JSON

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; cool that you acknowledge the potential shortcomings and extensions of the aproach

## Task 5
- Awarded: 0.5b
- Commentary: the report could have investigated where the failures or errors occur a bit

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task 8 - cool that you're careful about verification of how the inference process actually went - you can verify new features like this by making a 'crazy' rule that leads to an outcome that would not have happened otherwise - and once you see that it gets applied, you can develop your regular, specialized artifact (be it a rule, skill, or anything else); task 10 - for cross-checking the answers, you could speed up the process by spawning sub-agents and comparing their output - provided that with you harness, you can achieve agent diversity similar to what you achieve by using multiple tools

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b
