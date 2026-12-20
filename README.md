# キャッシュ管理システム

Python で容量制限付きのインメモリキャッシュを実装し、テスト駆動開発（TDD）を実践するための課題です。容量に達した状態で新しいキーを登録すると、指定した置換アルゴリズムに従って既存のキーを1件削除します。

## セットアップ

Python 3.10 以上と [uv](https://docs.astral.sh/uv/) を使用します。以下のコマンドはリポジトリのルートで実行してください。

```sh
uv sync --locked --all-extras --dev
```

## 使用例

`Cache` に最大件数と置換アルゴリズムのクラスを渡します。次の例では、同じ操作でも FIFO と LRU で残るキーが変わります。

```sh
PYTHONPATH=src uv run python - <<'PY'
from cache_manager import Cache, FIFO, LRU

for algorithm in (FIFO, LRU):
    cache = Cache(2, algorithm)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    print(algorithm.__name__, cache.get("a"), cache.get("b"), cache.get("c"))
PY
```

```text
FIFO None 2 3
LRU 1 None 3
```

`get` はキーが存在しないときに `None` を返します。FIFO では最初に登録した `a` が削除されます。LRU では直前に `a` を読み出したため、`b` が削除されます。

## 置換アルゴリズム

| クラス | 削除するキーの選び方 |
| --- | --- |
| `FIFO` | 登録が最も古いキーを選びます。取得や上書きで順序は変わりません。 |
| `LRU` | 最後の登録・取得・上書きから最も時間が経ったキーを選びます。 |
| `SIEVE` | 取得や上書きで参照フラグを立てます。走査中にフラグが立っていれば解除して見送り、最初にフラグが立っていないキーを選びます。次回はその次から走査します。 |

独自の置換アルゴリズムを追加するには、`EvictionAlgorithm` を継承して `victim(entries)` で削除するキーを返します。取得成功時や上書き時に処理が必要なら、`access(entries, key)` も実装します。

## テストと静的チェック

```sh
uv run pytest tests
uv run ruff format --check
uv run ruff check
```

## 開発の進め方

Kent Beck の [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) に沿って、[仕様書](docs/spec.md) から[テストシナリオ](docs/test-list.md)を列挙しました。各サイクルで1項目をテストにし、既存のテストを含めてすべて通ることを確認しました。必要に応じてリファクタリングし、サイクルごとにコミットを分けています。

- [キャッシュと置換アルゴリズムの実装](src/cache_manager/__init__.py)
- [テストコード](tests/test_cache.py)
