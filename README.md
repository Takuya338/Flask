# Flask2 サンプルシステム

Flask + Docker を使ったサンプルアプリです。pytest（ユニットテスト）と Playwright（E2E テスト）によるテストが実行できます。

## 技術スタック

| 技術 | バージョン |
|------|-----------|
| Flask | 3.1.0 |
| pytest | 8.3.5 |
| Playwright | 1.51.0 |
| Python ベースイメージ | mcr.microsoft.com/playwright/python:v1.51.0-noble |

## ディレクトリ構成

```
.
├── app.py               # Flask アプリ本体
├── compose.yaml         # Docker Compose 設定
├── Dockerfile           # コンテナ定義
├── requirements.txt     # Python 依存パッケージ
├── pytest.ini           # pytest 設定
├── templates/
│   └── index.html       # ホーム画面テンプレート
└── tests/
    ├── test_app.py      # ユニットテスト
    └── e2e/
        └── test_home.py # E2E テスト（Playwright）
```

## エンドポイント

| メソッド | パス | 説明 |
|---------|------|------|
| GET | `/` | ホーム画面 |
| GET | `/health` | ヘルスチェック (`{"status": "ok"}`) |

## 使い方

### アプリの起動

```bash
docker compose up
```

ブラウザで http://localhost:5000 にアクセス。

### ユニットテスト + E2E テストの実行

```bash
docker compose --profile test run --rm test
```

`web` サービスが起動してヘルスチェックが通ってから `pytest` が実行されます。

### コンテナの停止・削除

```bash
docker compose down
```

## CI（GitHub Actions）

`.github/workflows/ci.yml` により、Pull Request 作成・更新時に自動でテストが実行されます。

### ワークフローの概要

| ステップ | 内容 |
|---------|------|
| Checkout | リポジトリのチェックアウト |
| Run tests in Docker | `docker compose --profile test up` でコンテナを起動してテスト実行 |
| Cleanup Docker containers | テスト後にコンテナ・ボリュームを削除 |
| Upload evidence artifacts | `evidences/` 配下のファイルを Artifact としてアップロード |
| Create or update PR comment | テスト結果をプルリクエストにコメント |

### テスト結果のエビデンスをダウンロードする

E2E テスト（Playwright）で保存されたスクリーンショット・録画などは GitHub Actions の Artifact として保存されます。

1. GitHub のリポジトリページで **Actions** タブを開く
2. 対象の Workflow 実行を選択
3. ページ下部の **Artifacts** セクションから `test-evidences` をダウンロード（ZIP 形式）

> エビデンスファイルがない場合（テストが E2E まで到達しなかった場合など）は Artifact はアップロードされません。
