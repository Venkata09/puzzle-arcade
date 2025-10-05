
# Puzzle Arcade (Multi‑Language)

Showcase the same puzzle implemented in **Go, Python, Java, and Node.js**.
Starter puzzle: **N‑Queens** — count number of solutions for N=8 (should be 92).

## Structure
```
puzzle-arcade/
  go/        # Go module
  python/    # Python package (pytest)
  java/      # Java (Maven)
  node/      # Node.js (npm + vitest)
```
Each implementation exposes:
- `solve(n int) -> count` (or equivalent) and a CLI entry to run `n=8`.
- Unit tests asserting `solve(8) == 92`.

## Quick Start

### Go
```bash
cd go
go run ./cmd/nqueens
go test ./...
```

### Python
```bash
cd python
python -m venv .venv && . .venv/Scripts/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python -m nqueens 8
```

### Java (Maven)
```bash
cd java
mvn -q -e -DskipTests=false test
mvn -q -DskipTests package
java -jar target/nqueens-1.0.0.jar 8
```

### Node.js
```bash
cd node
npm install
npm test
node index.js 8
```

## Next Steps / Portfolio Ideas
- Add **Conway's Game of Life** with a concurrent Go version (goroutines per stripe).
- Add **Sudoku** backtracking with heuristics; **Maze** generator/solver (DFS/BFS).
- Add **benchmarks** across languages; plot results.
- Add **CI** with GitHub Actions (Go/Python/Java/Node matrices).
- Add **web UI** (React) that calls the Node or Go HTTP API.
- Extend to **C#** or **Rust** for breadth.

MIT License.
