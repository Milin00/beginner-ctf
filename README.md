# Beginner CTF

**CTF初心者向けのローカル学習プラットフォーム**

Beginner CTFは、CTF（Capture The Flag）を初めて学ぶ人を対象とした、教材型のセキュリティ学習Webアプリケーションです。

単に問題を解いてFlagを取得するだけでなく、脆弱性が発生する仕組み、攻撃が成立する原理、そして適切な防御方法を理解することを目的としています。

本プロジェクトは個人の学習・開発を目的としており、利用者がGitHubからCloneして、自分のPC上で実行することを想定しています。

---

## Project Goals

本プロジェクトでは、以下の学習体験を提供することを目指しています。

- CTFの基本的な考え方と問題への取り組み方を学ぶ
- Webアプリケーションの脆弱性と攻撃手法を理解する
- Linuxの基本操作とコマンドラインの使い方を学ぶ
- 暗号技術やデジタルフォレンジックの基礎を学ぶ
- 脆弱性が発生する原因と具体的な対策を理解する

## Planned Features

以下は今後実装を予定している機能です。

| Category | Description |
|---|---|
| Web | SQL Injection、IDORなどのWeb脆弱性を学習 |
| Linux | Linuxコマンドを模擬環境で学習 |
| Cryptography | 暗号技術の基礎と解析方法を学習 |
| Forensics | ファイルやデータの解析を学習 |
| Network | ネットワークの仕組みと解析を学習 |

その他の予定機能：

- 難易度別のCTF問題
- 段階的なヒント機能
- 問題ごとの詳細な解説
- 学習進捗の管理・可視化
- Web脆弱性を体験できる実習環境
- 学習データのバックアップ・復元

※上記は開発予定の機能を含みます。現時点ですべての機能が利用できるわけではありません。

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend |
| Django 5.2 LTS | Web Framework |
| SQLite | Database |
| HTML / CSS | Frontend |
| JavaScript | Frontend Interaction |
| Git / GitHub | Version Control |

## Requirements

- Windows 11
- Python 3.12
- Google Chrome
- Git

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Milin00/beginner-ctf.git
cd beginner-ctf
```

### 2. Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Start the development server

```powershell
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

ブラウザから以下にアクセスします。

```text
http://127.0.0.1:8000/
```

※インストール・起動手順は開発の進行に合わせて更新します。

---

## Project Structure

beginner-ctf/
├── config/                 # Django project configuration
├── challenges/             # Django application
├── learning/               # Learning records
├── dashboard/              # Dashboard
├── lab/                    # Web lab management
├── challenge_data/         # CTF challenge data
│   ├── web/
│   ├── linux/
│   ├── crypto/
│   ├── forensics/
│   └── network/
├── templates/
├── static/
├── backups/                # Local backup data (Git管理対象外)
├── manage.py
├── requirements.txt
└── ...

※ディレクトリ構成は開発予定を含みます。

---

## Security Notice

本プロジェクトは、セキュリティ技術の学習を目的としたローカル実行環境です。

- 学習用のダミーデータを使用します。
- Web実習環境はローカルPC上で動作します。
- 実習環境では任意のOSコマンドやスクリプトを実行できない設計を目指します。
- 本プロジェクトは、実際のシステムや第三者のサービスに対する無許可の攻撃を目的としていません。

実習環境にはOSレベルの完全な隔離機能はありません。信頼できないネットワークや第三者の環境に公開しないでください。

詳細は [SECURITY.md](SECURITY.md) を参照してください。

---

## Development

開発時は以下のブランチ運用を基本とします。

| Branch | Purpose |
|---|---|
| `main` | 安定版 |
| `develop` | 開発統合 |
| `feature/*` | 新機能 |
| `fix/*` | バグ修正 |

開発ルールやPull Requestの手順は [CONTRIBUTING.md](CONTRIBUTING.md) に記載します。

## License

本プロジェクトのソースコードはMIT Licenseで公開しています。

問題データ、画像、配布ファイルなどの第三者コンテンツについては、それぞれのライセンス・利用条件を確認してください。

## Project Status

<em>Under Development</em>

現在、開発環境の構築と基本機能の実装準備を進めています。

機能や仕様は開発の進行に伴って変更される場合があります。