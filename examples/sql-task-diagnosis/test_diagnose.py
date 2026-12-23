from diagnose import diagnose

CASES = [
    ("Syntax error at line 3: mismatched input", "syntax"),
    ("Table not found: dwd_order_di", "schema_missing"),
    ("permission denied for table dim_user", "permission"),
    ("Query timeout after 3600s", "timeout_resource"),
    ("upstream not ready: partition 2026-12-22 missing", "upstream_dependency"),
    ("duplicate key value violates unique constraint", "data_quality"),
    ("字段不存在: user_level", "schema_missing"),
    ("something totally unexpected happened", "unknown"),
    ("", "unknown"),
]

def test_categories():
    for text, expected in CASES:
        assert diagnose(text).category == expected, text

def test_unknown_needs_manual_review():
    d = diagnose("???")
    assert d.need_manual_review and not d.rerun_after_confirm

def test_permission_not_auto_rerun():
    assert not diagnose("access denied").rerun_after_confirm

if __name__ == "__main__":
    test_categories(); test_unknown_needs_manual_review(); test_permission_not_auto_rerun()
    print(f"all {len(CASES)} category cases + safety checks passed")
