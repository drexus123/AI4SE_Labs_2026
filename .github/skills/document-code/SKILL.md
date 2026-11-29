---
name: document-code
description: Create or update a Markdown document explaining code in a specified file or folder.
argument-hint: "[file or folder]"
user-invocable: true
disable-model-invocation: true
---

# Document code

Read the specified source file or relevant files in the specified folder. Create or update a concise Markdown document that explains the code's purpose, important components, and how they fit together. Document only behavior supported by the code; do not guess.

- For a file, write `<filename>.md` beside it (for example, `main.py` → `main.py.md`).
- For a folder, write `CODE_DOCUMENTATION.md` inside it.
- If the documentation file already exists, preserve and improve its useful content.
- Do not modify the source code. If no target file or folder is provided, ask which one to document.
