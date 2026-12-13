# knowledge-graph — 文献知识图谱构建 Skill

面向「玻尔科学空间挑战赛 · Reading 15 文献知识图谱构建」的参赛 Skill。

围绕一个明确科研主题，从论文抽取实体和关系、绑定证据并支持基本查询，产出可运行的图谱工作流。核心能力：**抽得准**（实体真实出现不补常识）、**连得对**（关系有证据、方向与原文一致）、**对得齐**（别名归一给依据不误合并）、**查得到回得去**（节点边可回原文）。

## 结构
SKILL.md + references/（entities/relations/alignment/query）+ SUBMISSION.md

## 使用
放入 `~/.bohrium/skills/knowledge-graph/`，对 Agent 说「请用 knowledge-graph 把这几篇论文建成图谱」，即可触发。

## 输出
带证据的节点与边（JSON/GraphML）+ 实体与关系类型定义（schema）+ 至少 3 个真实查询 + 可读图谱导出文件。
