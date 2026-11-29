# Local word-counter MCP server

This server exposes one read-only MCP tool, `count_words`. Give it a file or folder path inside the repository. It counts whitespace-separated words in UTF-8 text; folder scans skip `.git`, virtual environments, dependency directories, symlinks, and unreadable or binary files.

## Setup

Install the dependency using the same Python interpreter configured as `command` in the repository-root `.mcp.json`:

```powershell
python -m pip install -r Week_08_Dissecting\Assignments\Task_7\requirements.txt
```

In VS Code, select the **Copilot** session target and enable the workspace-root `.mcp.json` MCP configuration if prompted. Start a new chat, approve the local server after reviewing it, and try:

```text
Use the local-word-counter MCP tool to count words in Week_08_Dissecting/Assignments/Task_4/MergeSort.java.
```
