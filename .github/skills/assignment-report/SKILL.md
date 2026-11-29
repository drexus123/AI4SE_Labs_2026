---
name: assignment-report
description: Create or update a concise, evidence-based report for a course assignment. Use when the user asks for an assignment report or invokes /assignment-report.
argument-hint: "[assignment task file or folder]"
user-invocable: true
disable-model-invocation: true
---

# Assignment report

Create or update the report requested for the specified assignment.

1. Read the assignment prompt, especially its required outputs and report criteria.
2. Inspect only the relevant implementation, artifacts, results, and test output needed to substantiate the report.
3. Follow `.github/instructions/Results.instructions.md` and satisfy every explicit requirement in the assignment.
4. Use the report location requested by the user or assignment. If neither identifies a clear location, ask before creating a file.
5. Report only verified work. Do not invent results, claim tests passed without running or checking them, or hide failed checks; state what was not verified.
6. Keep the report concise, clear, and focused on relevant decisions, findings, and outcomes.
7. Change only the report unless the user separately asks for implementation changes.

Finish by briefly summarizing the report file created or updated and any validation performed.
