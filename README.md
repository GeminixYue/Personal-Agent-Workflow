# 使用指南

首选直接把 Workflow.md 交给目标项目中的 Agent，复制开头的首次配置指令。无需 Python。保留原文件作为母版，日常开发在目标仓库新会话中直接提需求。

## 可选工具

解压后在工具包目录运行。需要 Python 3.9 或以上，仅用标准库。以下示例生成一个游戏项目的候选文件，目标必须是尚不存在的临时目录。不要把项目路径传给 draft。

~~~powershell
python paw.py draft ./draft-game --modules research delivery game
python paw.py check ./draft-game --modules research delivery game
~~~

可选模块为 research、delivery、game、web、agent、science。省略 --modules 只生成或检查核心。让 Agent 依据 Workflow.md 补齐项目事实、合并草案并核对差异。草案不是完成配置的项目。无需把工具包复制进仓库。

采用标准段落和默认目录布局时，可以将 check 的路径换为实际仓库根目录并列出预期模块。退出码 0 代表指定段落与链接通过文本检查。未列出的模块不在检查范围。缺失、重复或定制会提示人工复核，勿自动覆盖。非标准布局按母版手工核对。工具不会自动安装或升级，不检查权限、规则冲突、语义正确性或客户端加载。

## 如何判定配置完成

打开目标项目的新会话，不附带母版。请 Agent 只读说明一处文案修改和一次旧数据迁移各自如何推进。对照真实项目入口、测试命令和授权边界。若回答与实际不符，核对打开的目录、工具支持的入口和局部覆盖文件。没有验证前把自动加载标为未知。
