package practice;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import org.junit.jupiter.api.Test;

public class TwoSumTest {
    @Test
    public void testTwoSum() {
        int[] got = TwoSum.twoSum(new int[]{2,7,11,15}, 9);
        assertArrayEquals(new int[]{0,1}, got);
    }
}
