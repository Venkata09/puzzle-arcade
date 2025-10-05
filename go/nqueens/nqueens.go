
package nqueens

// Solve returns the number of ways to place n queens on an n×n board.
func Solve(n int) int {
    cols := make([]bool, n)
    diag1 := make([]bool, 2*n) // r+c
    diag2 := make([]bool, 2*n) // r-c+n
    var count int
    var dfs func(r int)
    dfs = func(r int) {
        if r == n {
            count++
            return
        }
        for c := 0; c < n; c++ {
            d1 := r + c
            d2 := r - c + n
            if cols[c] || diag1[d1] || diag2[d2] {
                continue
            }
            cols[c], diag1[d1], diag2[d2] = true, true, true
            dfs(r + 1)
            cols[c], diag1[d1], diag2[d2] = false, false, false
        }
    }
    dfs(0)
    return count
}
