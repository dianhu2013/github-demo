#!/usr/bin/env python3
"""极简命令行待办清单，数据保存在 todos.json。"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("todos.json")


def load():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save(items):
    DATA_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def main():
    args = sys.argv[1:]
    if not args:
        print("用法: python todo.py <add|list|done|rm> [参数]")
        return

    items = load()
    cmd = args[0]

    if cmd == "add" and len(args) > 1:
        text = " ".join(args[1:])
        items.append({"text": text, "done": False})
        save(items)
        print(f"已添加: {text}")

    elif cmd == "list":
        if not items:
            print("暂无待办")
        for i, item in enumerate(items, 1):
            mark = "x" if item["done"] else " "
            print(f"{i}. [{mark}] {item['text']}")

    elif cmd in ("done", "rm") and len(args) > 1:
        try:
            idx = int(args[1]) - 1
            if 0 <= idx < len(items):
                if cmd == "done":
                    items[idx]["done"] = True
                    print(f"已完成: {items[idx]['text']}")
                else:
                    print(f"已删除: {items.pop(idx)['text']}")
                save(items)
            else:
                print("编号超出范围")
        except ValueError:
            print("编号必须为数字")

    else:
        print("参数不正确，参见用法说明")


if __name__ == "__main__":
    main()
