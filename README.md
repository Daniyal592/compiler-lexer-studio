An interactive, production-ready Compiler Front-End development tool built in Python using CustomTkinter. It demonstrates Phase 1 compilation mechanics by translating source code character streams into an atomic Token stream, building an active Symbol Table registry, and generating line/column coordinate diagnostic error logs.

- **Deterministic Scanning Architecture:** Processes source text sequentially with pointer lookahead logic for multi-character tokens.
- **Dynamic Symbol Table:** Tracks user identifiers, infers variable data types, and records declaration coordinates.
- **Robust Error Engine:** Accurately traps lexical violations (e.g., malformed literals like `5x`, unauthorized characters like `@`) without crashing.

```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/compiler-lexer-studio.git](https://github.com/YOUR_USERNAME/compiler-lexer-studio.git)
cd compiler-lexer-studio

pip install customtkinter

python main.py