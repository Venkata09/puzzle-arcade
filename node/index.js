
export function solve(n) {
  const cols = new Array(n).fill(false);
  const d1 = new Array(2*n).fill(false);
  const d2 = new Array(2*n).fill(false);
  function dfs(r) {
    if (r === n) return 1;
    let count = 0;
    for (let c = 0; c < n; c++) {
      const dd1 = r + c;
      const dd2 = r - c + n;
      if (cols[c] || d1[dd1] || d2[dd2]) continue;
      cols[c] = d1[dd1] = d2[dd2] = true;
      count += dfs(r+1);
      cols[c] = d1[dd1] = d2[dd2] = false;
    }
    return count;
  }
  return dfs(0);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const n = Number(process.argv[2] || 8);
  console.log(`N-Queens solutions for n=${n}:`, solve(n));
}
