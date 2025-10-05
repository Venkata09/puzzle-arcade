
package arcade;

import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

public class SolverTest {
    @Test
    public void testSolve8() {
        assertEquals(92, Solver.solve(8));
    }
}
