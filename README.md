# CQI持续质量改进技能（cqi-improvement）

> 主色：`#C8102E` ｜ 类型：混合式双版（生成/改进类）

## 一句话简介
以 PDCA / DMAIC 风格引导构建持续质量改进方案，输出 **MD + HTML 双版**，解决改进无方法、无闭环的难题。

## 适用角色
质量改进工程师、过程工程师、持续改进推进者、品质经理。

## 何时使用
- 发起 CQI 项目需要规范方案；
- 质量问题反复发生，需系统方法专项改进；
- 写改进计划/立项书，需统一结构便于评审；
- PDCA 推进中需把"计划—实施—检查—处理"落到纸面闭环。

## 产出物
| 文件 | 说明 |
|------|------|
| `CQI改进方案.md` | 标准结构化文档（八步闭环） |
| `CQI改进方案.html` | 精美网页版，用于立项与演示（主色 #C8102E） |

## 使用方式
1. 在对话中按引导逐项提供信息（选题/现状/目标/根因/对策/验证/标准化/回头）；
2. 确认大纲；
3. Agent 调用 `scripts/build_report.py` 生成双版。

本地脚本跑通（内置小样本）：
```bash
python scripts/build_report.py --demo --md-out CQI改进方案.md --html-out CQI改进方案.html
```
或用自己的结构化 JSON：
```bash
python scripts/build_report.py --input result.json --md-out CQI改进方案.md --html-out CQI改进方案.html
```

## 与参考技能的区别
`CQI特殊过程评估` 聚焦热处理/电镀/涂装/焊接等特殊过程的 CQI 评估打分；本技能是**通用 CQI 改进方案生成器**，适用于任何质量改进课题，不限定特殊过程。

## 设计规范
- 简体中文文档，代码标识符英文；
- 主色 `#C8102E`；
- 防幻觉：不确定项标「待企业补充」，不编造标准号/数据；
- 去商业化：无营销人设、无付费引导。

## 联动
上游 `capa-management` / `toc-constraint`；下游 `raci-matrix`；横向协同 `5why-analysis`、FMEA/CP；特殊过程评估转 `CQI特殊过程评估`。
