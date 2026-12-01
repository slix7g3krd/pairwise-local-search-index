import pytest
import desktop.searchidx as mod

CASES = [
    ("srch_index_delta", (1,)),
    ("srch_shard_rebuild", (1,)),
    ("srch_ime_commit", (1,)),
    ("srch_highlight_map", (1,)),
    ("srch_index_migrate", (1,)),
    ("srch_prewarm", (1,)),
    ("load_searchidx", (1,)),
    ("build_searchidx", (1,)),
    ("render_searchidx", (1,)),
    ("validate_searchidx", (1,)),
    ("metrics_searchidx", (1,)),
    ("audit_searchidx", (1,)),
    ("fallback_searchidx", (1,)),
    ("determinism_searchidx", (1,)),
    ("replay_searchidx", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
