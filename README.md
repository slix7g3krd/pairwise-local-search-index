# pairwise-local-search-index

## 领域

应用开发

## 主题

本地搜索倒排索引增量更新

## 说明

索引按变更增量应用、重建按目录分片、输入按组合结束触发。

## 目录

- `desktop/__init__.py`
- `desktop/searchidx.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_searchidx.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
