## AI Agent Boot.dev Exercise

This repository contains a hands-on exercise from the Boot.dev platform focused on building a simple, modular AI agent in Python. The agent plans and executes function calls to interact with a workspace: list files, read content, execute Python scripts, and write files. It uses Google's Generative AI client to iteratively reason and call tools based on the user's prompt.

### Thanks to Boot.dev
[boot.dev](https://www.boot.dev?bannerlord=paulcortes)



### What it does
- Prompts a model with your request and a system instruction.
- Lets the model plan with tool calls (function calls) to:
	- List files and directories
	- Read file contents
	- Execute Python files with optional arguments
	- Write or overwrite files
- Feeds tool results back to the model for iterative refinement until a final textual answer is produced.

### Project structure
- `main.py`: Entry point that orchestrates the conversation loop with the model and wires available tools.
- `functions/`: Package with tool implementations and their public API.
	- `get_files_info.py`: List directory items with sizes and type.
	- `get_file_content.py`: Read a file (truncated for safety).
	- `run_python.py`: Safely execute a Python file within a working directory.
	- `write_file.py`: Create/overwrite files within a working directory.
	- `call_function.py`: Dispatch function calls coming from the model.
	- `__init__.py`: Exposes a clean public API and function schemas.
- `calculator/`: A small sample project used by the agent when executing files.
- `tests.py`: Small runner to test the Python file execution tool.
- `pyproject.toml` and `uv.lock`: Dependencies and lockfile.

### Requirements
- Python 3.11+
- A Google Generative AI API key (environment variable `GEMINI_API_KEY`).
- Packages as specified in `pyproject.toml`.

### Setup
1. Create a virtual environment and install dependencies:
	 - Using uv (recommended):
		 ```bash
		 uv sync
		 ```
	 - Or with pip:
		 ```bash
		 pip install -r requirements.txt  # if you export one, otherwise use pyproject/uv
		 ```
2. Export your API key:
	 ```bash
	 export GEMINI_API_KEY="<your_key>"
	 ```
	 You can also create a `.env` file with `GEMINI_API_KEY=...` (loaded via `python-dotenv`).

### Run the agent
Pass your prompt as an argument. Use `--verbose` to see tool call details and token usage.

```bash
python3 main.py "List files in the calculator project" --verbose
```

The agent will iterate up to a fixed number of steps, executing tool calls as needed, and then print a final answer when the model produces text.

### Notes on safety
- Tools are constrained to a working directory and prevent path traversal outside of it.
- File reads are truncated to a maximum number of characters to avoid huge outputs.
- Python script execution is time-limited and restricted to `.py` files.

