#!/usr/bin/env python3
import argparse, os, re

def to_slug(s: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', s.strip().lower()).strip('-')

def to_pascal(s: str) -> str:
    return ''.join(p.capitalize() for p in re.split(r'[^a-zA-Z0-9]+', s) if p)

def to_pyname(s: str) -> str:
    # valid Python package/module name
    return re.sub(r'[^a-zA-Z0-9]+', '_', s.strip().lower()).strip('_')

GO_TMPL = """package {pkg}

func TwoSum(nums []int, target int) []int {{
    idx := make(map[int]int)
    for i, v := range nums {{
        if j, ok := idx[target - v]; ok {{
            return []int{{j, i}}
        }}
        idx[v] = i
    }}
    return nil
}}
"""

GO_TEST_TMPL = """package {pkg}

import "testing"

func TestTwoSum(t *testing.T) {{
    got := TwoSum([]int{{2,7,11,15}}, 9)
    if len(got) != 2 || got[0] != 0 || got[1] != 1 {{
        t.Fatalf("TwoSum mismatch: got=%v want=[0 1]", got)
    }}
}}
"""

PY_TMPL = '''def two_sum(nums: list[int], target: int) -> list[int]:
    idx = {}
    for i, v in enumerate(nums):
        j = idx.get(target - v)
        if j is not None:
            return [j, i]
        idx[v] = i
    return []
'''

PY_TEST_TMPL = '''from problems.{py_pkg}.{py_mod} import two_sum

def test_two_sum():
    assert two_sum([2,7,11,15], 9) == [0,1]
'''

JAVA_TMPL = """package practice;

import java.util.*;

public class {ClassName} {{
    public static int[] twoSum(int[] nums, int target) {{
        Map<Integer, Integer> idx = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {{
            int v = nums[i];
            Integer j = idx.get(target - v);
            if (j != null) return new int[]{{j, i}};
            idx.put(v, i);
        }}
        return new int[]{{}};
    }}
}}
"""

JAVA_TEST_TMPL = """package practice;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import org.junit.jupiter.api.Test;

public class {ClassName}Test {{
    @Test
    public void testTwoSum() {{
        int[] got = {ClassName}.twoSum(new int[]{{2,7,11,15}}, 9);
        assertArrayEquals(new int[]{{0,1}}, got);
    }}
}}
"""

def scaffold_go(root, slug):
    pkg = slug.replace('-', '')
    base = os.path.join(root, "go", "problems", slug)
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, slug + ".go"), "w", encoding="utf-8") as f:
        f.write(GO_TMPL.format(pkg=pkg))
    with open(os.path.join(base, slug + "_test.go"), "w", encoding="utf-8") as f:
        f.write(GO_TEST_TMPL.format(pkg=pkg))

def scaffold_python(root, slug):
    py_pkg = to_pyname(slug)
    base = os.path.join(root, "python", "problems", py_pkg)
    os.makedirs(base, exist_ok=True)
    # ensure packages exist
    pkg_root = os.path.join(root, "python", "problems")
    os.makedirs(pkg_root, exist_ok=True)
    open(os.path.join(pkg_root, "__init__.py"), "a").close()
    open(os.path.join(base, "__init__.py"), "a").close()
    # module + test
    with open(os.path.join(base, py_pkg + ".py"), "w", encoding="utf-8") as f:
        f.write(PY_TMPL)
    with open(os.path.join(root, "python", f"test_{py_pkg}.py"), "w", encoding="utf-8") as f:
        f.write(PY_TEST_TMPL.format(py_pkg=py_pkg, py_mod=py_pkg))

def scaffold_java(root, slug):
    class_name = to_pascal(slug)
    main_dir = os.path.join(root, "java", "src", "main", "java", "practice")
    test_dir = os.path.join(root, "java", "src", "test", "java", "practice")
    os.makedirs(main_dir, exist_ok=True)
    os.makedirs(test_dir, exist_ok=True)
    with open(os.path.join(main_dir, class_name + ".java"), "w", encoding="utf-8") as f:
        f.write(JAVA_TMPL.format(ClassName=class_name))
    with open(os.path.join(test_dir, class_name + "Test.java"), "w", encoding="utf-8") as f:
        f.write(JAVA_TEST_TMPL.format(ClassName=class_name))

def main():
    ap = argparse.ArgumentParser(description="Scaffold a multi-language LeetCode-style problem")
    ap.add_argument("name", help="Problem name, e.g., 'two-sum'")
    ap.add_argument("--langs", nargs="+", default=["go","python","java"], choices=["go","python","java"])
    ap.add_argument("--root", default=".", help="Repo root (default: .)")
    args = ap.parse_args()

    slug = to_slug(args.name)
    root = os.path.abspath(args.root)

    if "go" in args.langs:
        scaffold_go(root, slug); print(f"[Go]     go/problems/{slug}")

    if "python" in args.langs:
        py_pkg = to_pyname(slug)
        scaffold_python(root, slug); print(f"[Python] python/problems/{py_pkg} + test_{py_pkg}.py")

    if "java" in args.langs:
        print(f"[Java]   java/src/... practice/{to_pascal(slug)}.java")
        scaffold_java(root, slug)

    print("\nRun tests:")
    print(f"  Go:     cd go/problems/{slug} && go test -v")
    print(f"  Python: cd python && pytest -q test_{to_pyname(slug)}.py")
    print(f"  Java:   cd java && mvn -q test -Dtest={to_pascal(slug)}Test")

if __name__ == "__main__":
    main()
