from pathlib import Path
import sys


REQUIRED = [
    "论文/参赛论文.docx",
    "代码",
    "图表",
    "附录材料",
    "图表说明.md",
    "公式清单.tex",
    "提交检查清单.md",
]


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    print(f"检查目录: {root}")
    ok = True
    for item in REQUIRED:
        path = root / item
        if path.exists():
            print(f"[OK] {item}")
        else:
            print(f"[缺失] {item}")
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
