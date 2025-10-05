
package arcade;

public class Main {
    public static void main(String[] args) {
        int n = 8;
        if (args.length > 0) {
            try { n = Integer.parseInt(args[0]); } catch (NumberFormatException ignored) {}
        }
        System.out.printf("N-Queens solutions for n=%d: %d%n", n, Solver.solve(n));
    }
}
