# AI Coding Agent

This project is an extensible AI-powered coding agent framework that supports multiple AI backends (Google Gemini, OpenAI GPT) and provides tools for file management and code execution. It includes a sample calculator module and demonstrates how to build, extend, and test AI-driven developer tools.

## Features

- **Multi-Provider AI Client**: Easily switch between Gemini and OpenAI by setting environment variables.
- **File Management Tools**: List files, read file contents, write files, and run Python scripts programmatically.
- **Calculator Example**: A simple calculator module with CLI and unit tests.
- **Extensible Architecture**: Add new AI clients or tools with minimal changes.

## Project Structure

```
.
├── main.py                  # Entry point for the AI agent
├── call_function.py         # Function dispatcher for tool calls
├── pyproject.toml           # Project metadata and dependencies
├── Calculator/              # Example calculator module
│   ├── calculator.py        # Calculator logic
│   ├── main.py              # CLI for calculator
│   ├── Test.py              # Unit tests for calculator
│   └── testpkg/             # Example package with text files
├── clients/                 # AI client implementations
│   ├── base_client.py       # Abstract base client
│   ├── gemini_client.py     # Gemini API client
│   └── openai_client.py     # OpenAI API client
├── Functions/               # Tool implementations
│   ├── get_files_info.py    # List files in a directory
│   ├── get_file_content.py  # Read file content
│   ├── write_file.py        # Write content to file
│   └── run_python_file.py   # Run Python scripts
└── README.md                # Project documentation
```

## Setup

1. **Clone the repository**
2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # or use poetry/pipenv if preferred
   ```
4. **Set API keys**:
   - For Gemini: `export GEMINI_API_KEY=your_key`
   - For OpenAI: `export OPENAI_API_KEY=your_key`
   - (You can use a `.env` file as well)

## Usage

- **Run the AI agent**:
  ```bash
  python main.py
  ```
- **Run the calculator CLI**:
  ```bash
  python Calculator/main.py "2 + 3 * (4 - 1)"
  ```
- **Run calculator tests**:
  ```bash
  python Calculator/Test.py
  ```

## Adding New Tools or Clients

- Add new tool logic in the `Functions/` directory and register it in `call_function.py`.
- Implement new AI clients in `clients/` by extending `BaseAIClient`.

## License

MIT License
