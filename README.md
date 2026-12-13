# 玻尔科学空间 · 文献知识图谱构建 / v2.0

## 好任务

同一个指标可能由两台不同装置测得。分别登记概念、实例与来源，可以按论文复核边的方向、条件及证据。

## 好作品

将本目录放在 Agent 可读取处，加载 [SKILL.md](SKILL.md)。向 Agent 提供材料及目标，指定“使用 knowledge-graph 按原任务交付可复核结果”。先按任务定位原件，按技能正文处理，调用本目录的 [run.py](run.py) 辅助复核，再按任务格式提交。脚本与示例由本项目提供，Python 3.10+，无需联网。仅使用标准库，无需安装额外包。

输入 sources 为来源 ID→段落 ID→原文。nodes 含 id、label、type，edges 含 id、from、relation、to、conditions。两者都含 evidence 数组，每条含 source_id、paragraph_id、quote、strength。queries 的 where 按 node（任一端）、from、to、source_id、relation 或 conditions 等值相与过滤。输出子图数组。脚本验证字面出处和端点同源，跨篇综合判断在查询层表达。

### 最小调用示例（合成演示）

输入见 [example.json](example.json)。从本目录运行 `python run.py example.json > audit.json`。示例数据为 UTF-8，运行时在工作区另存同结构的真实输入。

## 好效果

两份合成材料共用指标，设备分别保留。四次查询的命中边数依次为 2、1、1、0。交换出处会触发短引或端点核查。

这里只记录微型功能测试。没有组织方固定案例或基础 Agent 的本地对照，不能据此推算正式分数。复核时固定输入版本、工具和时间预算，统计错误条目、可定位条目与应处理总数，记录重跑及人工处理成本。更换语料时保留原始 ID 和版本，更新示例副本并重跑，逐条记录误报与漏报。程序异常时检查输入键、路径和编码，按 SKILL.md 人工复核受影响的部分。

## 仓库版本

根目录为第二版作品。references/ 保留第一版历史材料，第二版运行无需加载。
