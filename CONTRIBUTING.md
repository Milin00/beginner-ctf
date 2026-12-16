# Contributing Guide

このドキュメントでは、`beginner-ctf` の開発に参加する際の環境構築、開発フロー、コーディング規約、テスト方法を定義します。

## 1. 開発環境

### 必要な環境

- Windows 11
- Python 3.12
- Django 5.2 LTS
- SQLite
- Git
- Visual Studio Code
- Google Chrome

### セットアップ

リポジトリをクローンします。

```powershell
git clone https://github.com/Milin00/beginner-ctf.git
cd beginner-ctf
```

仮想環境を作成して有効化します。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

依存パッケージをインストールします。

```powershell
python -m pip install -r requirements.txt
```

データベースを初期化します。

```powershell
python manage.py migrate
```

開発サーバーを起動します。

```powershell
python manage.py runserver
```

ブラウザから `http://127.0.0.1:8000/` にアクセスします。

## 2. ブランチ運用

以下のブランチ構成を採用します。

| ブランチ | 役割 |
|---|---|
| `main` | 安定版・リリース用 |
| `develop` | 開発内容の統合先 |
| `feature/*` | 新機能の開発 |
| `fix/*` | 不具合修正 |

### ブランチ名の例

```text
feature/challenge-list
feature/hint-system
fix/flag-validation
fix/dashboard-calculation
```

### 開発フロー

1. `develop` を最新状態にする。
2. `develop` から作業用ブランチを作成する。
3. 実装・テストを行う。
4. 変更をコミットしてリモートへPushする。
5. `develop` に対してPull Requestを作成する。
6. GitHub Actionsのチェックが成功したことを確認する。
7. `develop` にマージする。

`develop` への直接Pushは禁止します。

個人開発のため、Pull Requestのレビュー承認は必須としません。ただし、GitHub Actionsのチェック成功をマージ条件とします。

## 3. コミットメッセージ

変更内容が分かる簡潔なコミットメッセージを使用します。

以下のプレフィックスを推奨します。

| プレフィックス | 用途 |
|---|---|
| `feat:` | 新機能の追加 |
| `fix:` | 不具合修正 |
| `docs:` | ドキュメントの変更 |
| `test:` | テストの追加・修正 |
| `refactor:` | 内部構造の改善 |
| `chore:` | 環境・設定などの変更 |

例：

```text
feat: add challenge list page
fix: correct flag validation
docs: update system design
test: add challenge model tests
```

## 4. コーディング・品質管理

- Pythonのコード品質管理にはRuffを使用します。
- Djangoの標準的な設計・命名規則に従います。
- ビジネスロジックと画面表示の責務を分離します。
- 入力値は必ずサーバー側で検証します。
- セキュリティに関わる処理は、実装だけでなくテストでも確認します。
- 外部ライブラリは必要性を確認し、依存バージョンを管理します。

### Ruffによる確認

```powershell
python -m ruff check .
python -m ruff format --check .
```

## 5. テスト

変更をPushする前に、以下を実行してください。

```powershell
python manage.py check
python manage.py test
python -m ruff check .
python -m ruff format --check .
```

新しい機能を追加する場合は、正常系だけでなく異常系のテストも追加します。

特に以下の領域では、セキュリティ上の観点を含めてテストします。

- Flagの正誤判定
- ヒントの段階的解放
- 解説の閲覧制御
- SQL Injection演習環境
- IDOR演習環境
- Web演習環境の起動・停止
- 問題データの読み込みと検証
- バックアップ・復元

## 6. 問題データの追加

問題データを追加・変更する場合は、既存の問題データ形式に従います。

- 問題IDは一意にする。
- カテゴリー・難易度を既定の選択肢から指定する。
- ヒントは3段階で用意する。
- 解説には脆弱性の原因と対策を含める。
- 学習目標とタグを設定する。
- MarkdownのHTML禁止など、問題データのセキュリティ要件を守る。
- JSON Schemaによる検証を通過させる。

問題の追加時は、問題データだけでなく、必要に応じてテストや関連ドキュメントも更新してください。

## 7. セキュリティ上の注意

以下の情報をGitリポジトリに登録してはいけません。

- パスワード
- APIキー・アクセストークン
- 秘密鍵・証明書の秘密情報
- 個人情報
- `.env` ファイル
- `.venv/`
- `db.sqlite3`
- `backups/`

脆弱性を発見した場合は、公開Issueに詳細な攻撃手順や悪用可能な情報を投稿せず、管理者に非公開で報告してください。

本プロジェクトはローカル学習用であり、実在する第三者のシステムに対する攻撃を許可するものではありません。

## 8. ドキュメントの更新

仕様や設計を変更した場合は、関連するドキュメントも更新してください。

| ファイル | 更新対象 |
|---|---|
| `README.md` | プロジェクト概要・利用方法 |
| `REQUIREMENTS.md` | 機能・非機能要件 |
| `ROADMAP.md` | 開発計画・進捗 |
| `DESIGN.md` | システム構成・データ設計 |
| `SECURITY.md` | セキュリティ設計・安全利用方針 |
| `CONTRIBUTING.md` | 開発ルール |

仕様変更をコードだけに反映し、ドキュメントを古いままにしないでください。

## 9. ライセンス

ソースコードはMIT Licenseに基づいて公開します。

問題文、画像、配布ファイルなどの第三者コンテンツについては、ソースコードのライセンスとは別に利用条件を確認してください。

