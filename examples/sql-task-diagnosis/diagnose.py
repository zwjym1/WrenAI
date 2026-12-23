"""SQL task failure diagnosis (secondary development on WrenAI examples, Apache-2.0).

Rule-based, deterministic classifier: maps a failed data-task error message to a
failure category, a fix suggestion, and whether a rerun is safe after manual
confirmation. No LLM is involved; unknown errors are routed to manual review
instead of being guessed.
"""
from dataclasses import dataclass

RULES = [
    ("syntax", ["syntax error", "parse error", "mismatched input", "语法错误"],
     "定位报错行列，修正 SQL 语法后先在测试环境试跑", False),
    ("schema_missing", ["table not found", "column not found", "does not exist", "unknown column", "表不存在", "字段不存在"],
     "核对表/字段是否已上线或改名，更新语义层定义后再重跑", False),
    ("permission", ["permission denied", "access denied", "unauthorized", "无权限", "权限不足"],
     "走数据权限申请流程，授权通过前不要重跑", False),
    ("timeout_resource", ["timeout", "timed out", "out of memory", "resource exceeded", "超时", "内存溢出"],
     "检查数据倾斜与分区裁剪，缩小时间范围或拆分任务后重跑", True),
    ("upstream_dependency", ["upstream not ready", "dependency failed", "partition not found", "上游未就绪", "分区未产出"],
     "等上游分区产出并确认数据完整后重跑", True),
    ("data_quality", ["duplicate key", "null constraint", "data quality", "主键重复", "空值校验"],
     "先定位脏数据来源并修复清洗规则，再重跑", False),
]

@dataclass
class Diagnosis:
    category: str
    matched: str | None
    suggestion: str
    rerun_after_confirm: bool
    need_manual_review: bool

def diagnose(error_text: str) -> Diagnosis:
    text = (error_text or "").lower()
    for category, keywords, suggestion, rerun in RULES:
        for kw in keywords:
            if kw.lower() in text:
                return Diagnosis(category, kw, suggestion, rerun, False)
    return Diagnosis("unknown", None, "未命中已知规则，保留完整日志并转人工排查，不要盲目重跑", False, True)

if __name__ == "__main__":
    import sys, json
    print(json.dumps(diagnose(" ".join(sys.argv[1:])).__dict__, ensure_ascii=False, indent=2))
