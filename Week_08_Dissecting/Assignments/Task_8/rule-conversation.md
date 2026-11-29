# Task 8: Conversation about creating a rule

This transcript is reconstructed from the saved chat history for our earlier discussion about repository rules. Messages are reproduced as recorded. The assistant response to the first user message was not present in the saved history, so it is not guessed or added.

**User:** is it possible to create rules in vscode copilot

**Assistant:**

> Yes. VS Code Copilot supports custom instructions and rule files.
>
> - Repository-wide: [`.github/copilot-instructions.md`](/C:/Users/Matus/AI4SE_Labs_2026/.github/copilot-instructions.md)
> - Task-specific instructions: [`.github/instructions/`](/C:/Users/Matus/AI4SE_Labs_2026/.github/instructions/)
> - Instruction files use Markdown frontmatter such as `applyTo: "**"` to limit where rules apply.
> - VS Code also supports custom agents and skills.

**User:** soo creating rules is not like create new file as skill ? rules are directly in each skill ?

**Assistant:**

> Not exactly. **Rules/instructions and skills are separate mechanisms**, though a skill can refer to an instruction file.
>
> In your repository, [`.github/instructions/Results.instructions.md`](/C:/Users/Matus/AI4SE_Labs_2026/.github/instructions/Results.instructions.md) is a rule that applies to matching files, while [`.github/skills/assignment-report/SKILL.md`](/C:/Users/Matus/AI4SE_Labs_2026/.github/skills/assignment-report/SKILL.md) describes a report-writing workflow. The skill explicitly tells Copilot to follow that rule.
>
> You *can* put constraints directly in a skill, but they’ll guide Copilot when that skill is used. For Task 8’s example—a rule for every newly generated file—it belongs in a general instruction file, not just inside a skill.


**User:** okay now create the rule Whenever you generate a new file, include an info on what agent and model created it

**Assistant:**

> Created the repository rule: [Generated-file-metadata.instructions.md](/C:/Users/Matus/AI4SE_Labs_2026/.github/instructions/Generated-file-metadata.instructions.md).
>
> It applies across the repository and asks Copilot to identify the agent and model in each newly generated file. The rule is in place; testing it and saving conversation proof are separate Task 8 steps.

<!--
Created by: AI assistant using Copilot SDK in VS Code
Model: Not exposed in this session (repository attribution rule lists gpt-6-luna)
Created for: Week 8 Task 8 rule conversation record
-->
