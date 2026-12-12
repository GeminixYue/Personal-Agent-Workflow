"""Generate a separate draft or audit standard PAW sections. Python 3.9+."""
import argparse
import re
from pathlib import Path

source = Path(__file__).with_name("Workflow.md").read_text(encoding="utf-8-sig")
blocks = {m[1]: m[0] for m in re.finditer(
    r"<!-- PAW:([a-z]+):1[.]0 -->.*?<!-- /PAW:\1 -->", source, re.S)}
labels = dict(research="选型与陌生依赖", delivery="跨模块、排错或迁移",
              game="游戏交互与存档", web="页面与接口", agent="智能体产品", science="科研数据")
if set(blocks) != {"core", *labels}:
    raise SystemExit("模块源文件不完整")
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("action", choices=["draft", "check"])
p.add_argument("directory", type=Path)
p.add_argument("--modules", nargs="+", choices=list(labels), default=[])
args = p.parse_args()
root = args.directory
files = {}
index = []
for name in dict.fromkeys(args.modules):
    path = f"docs/agent-workflow/{name}.md"
    files[path] = (name, blocks[name])
    index.append(f"- [{labels[name]}]({path})")
files["AGENTS.md"] = ("core", blocks["core"])
if args.action == "draft":
    if root.exists() or root.is_symlink():
        raise SystemExit("拒绝写入已有路径，请指定全新草案目录")
    root.mkdir(parents=True)
    for path, (name, body) in files.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if name == "core" and index:
            body += "\n\n## 按任务查阅\n\n" + "\n".join(index)
        with target.open("x", encoding="utf-8") as f:
            f.write(body + "\n")
    print("草案已生成，仍需补项目事实并合并", root)
else:
    errors = []
    for path, (name, body) in files.items():
        target = root / path
        if not target.resolve().is_relative_to(root.resolve()) or not target.is_file():
            errors.append("缺失或越界 " + path)
            continue
        data = target.read_text(encoding="utf-8-sig")
        if body not in data or data.count("<!-- PAW:"+name+":") != 1 or data.count("<!-- /PAW:"+name+" -->") != 1:
            errors.append("版本、定制内容或重复标记需人工核对 " + path)
        if name == "core":
            for ref in index:
                if ref[ref.index("](")+1:] not in data:
                    errors.append("缺少链接 " + ref)
    if errors:
        raise SystemExit("\n".join(errors))
    print("所选标准段落及链接一致。未检查项目事实或自动加载。")
