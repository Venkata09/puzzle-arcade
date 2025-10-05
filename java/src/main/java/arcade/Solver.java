
package arcade;

public class Solver {
    public static int solve(int n) {
        boolean[] cols = new boolean[n];
        boolean[] d1 = new boolean[2*n];
        boolean[] d2 = new boolean[2*n];
        return dfs(0, n, cols, d1, d2);
    }
    private static int dfs(int r, int n, boolean[] cols, boolean[] d1, boolean[] d2) {
        if (r == n) return 1;
        int count = 0;
        for (int c = 0; c < n; c++) {
            int dd1 = r + c;
            int dd2 = r - c + n;
            if (cols[c] || d1[dd1] || d2[dd2]) continue;
            cols[c] = d1[dd1] = d2[dd2] = true;
            count += dfs(r+1, n, cols, d1, d2);
            cols[c] = d1[dd1] = d2[dd2] = false;
        }
        return count;
    }
}
