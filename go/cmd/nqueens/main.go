
package main

import (
    "fmt"
    "os"
    "strconv"

    "github.com/your-github-username/puzzle-arcade/go/nqueens"
)

func main() {
    n := 8
    if len(os.Args) > 1 {
        if v, err := strconv.Atoi(os.Args[1]); err == nil && v > 0 {
            n = v
        }
    }
    fmt.Printf("N-Queens solutions for n=%d: %d\n", n, nqueens.Solve(n))
}
