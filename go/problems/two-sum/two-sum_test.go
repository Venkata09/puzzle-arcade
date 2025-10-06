package twosum

import "testing"

func TestTwoSum(t *testing.T) {
    got := TwoSum([]int{2,7,11,15}, 9)
    if len(got) != 2 || got[0] != 0 || got[1] != 1 {
        t.Fatalf("TwoSum mismatch: got=%v want=[0 1]", got)
    }
}
