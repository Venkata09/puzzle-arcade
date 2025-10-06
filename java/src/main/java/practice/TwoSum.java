package practice;

import java.util.*;

public class TwoSum {
    public static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> idx = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int v = nums[i];
            Integer j = idx.get(target - v);
            if (j != null) return new int[]{j, i};
            idx.put(v, i);
        }
        return new int[]{};
    }
}
