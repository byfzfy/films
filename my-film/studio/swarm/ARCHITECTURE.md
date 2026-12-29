# Architecture
website (studio/web) -> job -> engine adapter -> log in stream-json -> make.mjs checks the files
Adapters: lib/desktop.mjs (Claude desktop app), lib/antigravity.mjs (Gemini, Claude through Antigravity), claude.exe (command line), studio/local/agent.mjs (this PC).

## Contracts
- `node studio/local/agent.mjs run` reads JSON on stdin {title, cwd, rules, deny, prompt, tools?, schema?} and writes the same lines as lib/desktop.mjs (`system`, `assistant` with tool_use, `user` with tool_result, one `result`).
- `node studio/local/senses/ask.mjs [--add-dir D] -p "<prompt with file paths>"` has the same arguments and output as agy.exe: plain text on stdout, exit 0. The prompt can ask for JSON only.
- `python -I studio/local/senses/hear.py <file> --json` measures sound; `look.py <files> --ask "..."` looks at pictures.
- `node studio/local/know/find.mjs "<question>" [--step plan] [--film x] [--n 6]` prints JSON [{source, title, text, score}]. `build.mjs` renews the index (only changed files).
- `node studio/local/web/find.mjs search|page|video|channel|trends ...` prints JSON with the source address and the time of every fact. Nothing found = empty list and a reason, never invented.
- Language model server: llama.cpp `C:/Users/gabri/studio-models/llama/bin/llama-server.exe`, port 8791, OpenAI-compatible, started and stopped only by studio/local/brain.mjs (lead). Agents use it when it runs; for tests they may use Ollama (11434) with qwen3.5:9b and must unload it afterwards (keep_alive 0).
- Whoever puts more than 1 GB on the graphics card holds the card lock (Python: `with gpu(name)` from studio/tools/models.py; Node: same file format, see there).
