
package nqueens

import "testing"

func TestSolve8(t *testing.T) {
    if got := Solve(8); got != 92 {
        t.Fatalf("Solve(8) = %d, want 92", got)
    }
}
