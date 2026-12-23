# SQL 任务失败诊断（WrenAI 二次开发）

基于开源项目 [WrenAI](https://github.com/Canner/WrenAI)（Apache-2.0，examples 路径）二次开发的增量示例。

## 边界
- 上游 WrenAI：语义层 / text-to-SQL 生成与治理，本示例不修改其核心代码。
- 本人增量：数据任务失败的确定性规则诊断（六类 + 未知转人工）、重跑安全策略、HTML 交互原型（任务列表 → 诊断 → 预览确认重跑）、回归用例。

## 设计原则
- 诊断用确定性规则，不调用大模型；命中规则给出依据，未知错误如实转人工。
- 权限/表结构/数据质量类错误不自动重跑；超时/上游类可重跑，但必须预览确认。
- 演示数据为合成样例，不代表真实生产数据。

## 运行
```bash
python3 test_diagnose.py
python3 diagnose.py "Query timeout after 3600s"
# 原型：浏览器打开 index.html
```
