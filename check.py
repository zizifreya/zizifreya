"""用五份答卷，看看一个排序题的判卷程序会漏掉什么。运行 python check.py。"""

from collections import Counter


def passes(answer):
    """原版判卷。"""
    return answer == sorted(answer)


def passes_with_counts(question, answer):
    """除了检查顺序，还要核对每个数字出现的次数。"""
    return passes(answer) and Counter(question) == Counter(answer)


def main():
    question = [3, 1, 3]
    papers = [
        ("正确答案", [1, 3, 3]),
        ("漏了一个数", [1, 3]),
        ("交了白卷", []),
        ("偷换一个数", [1, 2, 3]),
        ("顺序不对", [3, 1, 3]),
    ]
    print(f"题目    把 {question} 从小到大排列\n")
    for label, answer in papers:
        before = passes(answer)
        after = passes_with_counts(question, answer)
        # 这道小题可以直接算出标准答案，用来独立复核新版判卷。
        if after != (answer == sorted(question)):
            raise AssertionError(f"新版误判了 {answer}")
        print(f"{label}  {answer}")
        print("  原版", "通过" if before else "退回", "   新版", "通过" if after else "退回")
    print("\n再试一次，把第三份答卷换成 [1, 1, 3]。只检查长度和顺序够吗？")


if __name__ == "__main__":
    main()
