# Electric Cup Modeling Skill

面向“中国电机工程学会杯”全国大学生电工数学建模竞赛的 Codex skill。它的目标不是泛泛生成一篇数学建模文章，而是帮助 Codex 按竞赛论文标准完成从审题、建模、求解、绘图、写作到终稿自查的全流程产出。

## 核心能力

- 先澄清后动手：没拿到题目、数据和用户授权前，只做需求确认，不开始建模。
- 题型识别与模型选择：根据题目判断预测、优化调度、路径规划、设施选址、综合评价、电力系统分析等题型。
- 分阶段成稿：按“审题者 -> 执行者 -> 公式编辑者 -> 审稿者”四个角色推进。
- 竞赛论文结构：默认采用“问题重述、问题分析、模型假设、符号说明、模型建立与求解、模型评价、参考文献、附录”的中文论文结构。
- 每问两步展开：每个问题都必须按“模型建立”和“模型求解”组织，算法过程要写清输入、输出、初始化、迭代规则、约束检查、终止条件和复杂度。
- 公式规范：展示公式以 LaTeX 为唯一事实来源，默认带右编号；支持 Word 公式对象方案，也支持 MathType 后期人工接管的正文原位 LaTeX 方案。
- 图表规范：图表贴近正文，图注简短，正文解释图中现象；正文表格短小完整，长表和路线明细放入附录材料。
- 降低 AI 味：禁止把写作建议、审稿建议、生成策略说明写入论文正文。

## 安装方式

将 `electric-cup-modeling/` 文件夹复制到 Codex skills 目录：

```powershell
Copy-Item -Recurse -Force .\electric-cup-modeling "$env:USERPROFILE\.codex\skills\electric-cup-modeling"
```

重启 Codex 后即可在对话中调用。

## 调用示例

```text
使用 electric-cup-modeling skill，完成这个文件夹中的电工杯题目。
要求：中文论文，输出 论文/参赛论文.docx；每问必须按模型建立和模型求解展开；算法过程写详细；图表贴合正文；表格不要分页。
```

```text
使用 electric-cup-modeling skill，先作为审题者阅读题目和附件，只输出题意拆解、候选模型比较和风险清单。未经我确认不要开始写论文。
```

```text
使用 electric-cup-modeling skill，进入 MathType 手动接管模式。正文公式先保留可复制 LaTeX，公式不要额外写“LaTeX 标注”，后续我手动转 MathType。
```

## 推荐目录

```text
项目文件夹/
  题目与附件/
  官方要求/
  优秀论文/
  风格标杆/
  论文/
  代码/
  图表/
  附录材料/
```

## 关键禁区

- 不伪造数据、结果或参考文献。
- 不把第三方优秀论文改写成自己的论文。
- 不在正文写“从论文组织角度看”“图件的作用是”等内部审稿话术。
- 不用大表堆正文；长表、路线明细、完整代码对应关系放入附录材料。
- 不允许公式乱码、中文方框字、编号换行、表格跨页后直接交付。

## 文件说明

- `electric-cup-modeling/SKILL.md`：主 skill 规则。
- `electric-cup-modeling/references/output-conventions.md`：输出文件、论文、图表、公式和附录约定。
- `electric-cup-modeling/references/quality-rubric.md`：成品论文质量检查标准。
- `electric-cup-modeling/references/model-selection-cards.md`：电工杯常见题型的模型选择卡片。
- `electric-cup-modeling/scripts/check_submission_readiness.py`：提交前目录和文件检查脚本。

## 适用范围

目前专门针对“中国电机工程学会杯”电工数学建模竞赛优化，尤其适合电力、能源、调度、路径规划、设施选址、预测评价、优化求解类题目。
