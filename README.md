# Cache Manager (ソフトウェア工学中間課題)
## 概要
最大容量サイズを指定したキャッシュに値の保存と取り出しができるライブラリ。キャッシュの容量がいっぱいになった際のデータの置換アルゴリズムは、`EvictionAlgorithm`を継承したクラスのインスタンスを引数として渡すことで、付け替えが可能。

## 使い方
### キャッシュのインスタンス化
`Cache(capacity, eviction_algorithm)`

### 要素の取得
`get(key)` 

### 要素の追加
`put(key, value)`

## 環境構築
```shell
uv sync
```


## 行ったこと
### 手順
初めに記述した[テストシナリオ](https://github.com/wowazun/se-tdd-assignment/blob/main/docs/test_scenarios.md)をTDDで実装した。
全ての実装は以下の手順で行った。なお、テストシナリオの追加は思いついた際に順次追加した。

1. テストシナリオを一つ選ぶ
2. テストを実装し、落ちることを確認する
3. テストが通るように実装する
4. 必要があればリファクタをする。

### 実装
手順に記載したサイクルの各ステップをコミットとして分割したうえに、大まかな区切りでPRを作成し、マージをする方法で進めた。主な実装を行ったPRは以下の通りである。
- 基本的なキャッシュの機能を実装 [#5](https://github.com/wowazun/se-tdd-assignment/pull/5)
- FIFOでの置換を実装 [#6](https://github.com/wowazun/se-tdd-assignment/pull/6)
- LRUでの置換を実装 [#7](https://github.com/wowazun/se-tdd-assignment/pull/7)
- SIEVEでの置換を実装 [#10](https://github.com/wowazun/se-tdd-assignment/pull/10)

LRUを実装した段階ではアルゴリズムの変更を文字列で指定し、ifで分岐する方法を取っていた。しかし、文字列での分岐を行うと汚くなってしまったため、[#9](https://github.com/wowazun/se-tdd-assignment/pull/9)でアルゴリズムを別のクラスに分離する変更を行った。なお、コミットではrefactorと記載したが、コンストラクタに渡す引数を変えたことで、外から見た振る舞いが変わっているため、リファクタではなく、機能の追加であったのではないかとこれを書いているときに思った。

### CI
PR作成時とmainにpushした際に、回帰テストを自動で実行するためにGitHub ActionsでCIを導入した。回帰テストのほかに、RuffによるフォーマットおよびLintの自動検査も行っている。