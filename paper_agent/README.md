# 論文作成エージェント (Paper Creation Agent)

学術論文の作成を支援するAIエージェントです。文献調査から論文執筆、改善まで、一連のプロセスを自動化します。

## 🎯 主な機能

### 1. 文献調査 (Literature Survey)
- 最新の学術情報を自動取得
- 構造化されたファイル生成
- 引用形式の自動生成

### 2. 論文執筆 (Writing Paper)
- 適切な論文形式で自動執筆
- セクション間の整合性確保
- 標準的な学術論文構造をサポート

### 3. 論文改善 (AI Improvement)
- AI による包括的な文章改善
- 複数セクションの効率的管理
- 学術基準に準拠した最終調整
- PDF出力機能

## 📁 プロジェクト構成

```
paper_agent/
├── paper_create/              # エージェント本体
│   ├── agent.py              # エージェント定義
│   ├── deploy.py             # Vertex AIへのデプロイスクリプト
│   ├── tools/                # エージェントツール
│   │   ├── Literature_survey.py  # 文献調査ツール
│   │   ├── writing_paper.py      # 論文執筆ツール
│   │   ├── AI_improvement.py     # 改善ツール
│   │   ├── join.py               # ツール統合
│   │   └── __init__.py
│   ├── prompt.py             # プロンプト定義
│   ├── settings.py           # 設定
│   └── __init__.py
├── .env                      # 環境変数設定
├── requirements.txt          # 依存パッケージ
└── README.md                 # このファイル
```

## 🚀 5分でできるセットアップガイド

### 前提条件

- Python 3.9以上
- Google Cloud プロジェクト
- ADK (Agent Development Kit) がインストール済み

### ステップ 1: 依存パッケージのインストール

```bash
pip install google-adk
```

### ステップ 2: Google Cloud の認証設定

```bash
# Google Cloud にログイン
gcloud auth login

# アプリケーションのデフォルト認証情報を設定
gcloud auth application-default login

# プロジェクトを設定
gcloud config set project agent-vi-473112
```

### ステップ 3: 環境変数の確認

`.env` ファイルが既に用意されています:

```properties
GOOGLE_CLOUD_PROJECT=agent-vi-473112
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_STORAGE_BUCKET=agent-test-0925
STAGING_BUCKET=gs://agent-test-0925
GOOGLE_GENAI_USE_VERTEXAI="True"
```

### ステップ 4: ローカルでテスト

```bash
# プロジェクトディレクトリに移動
cd /Users/teshigawaraosamutaira/Desktop/paper_agent

# エージェントをローカルでテスト
adk web paper_create
```

ブラウザで `http://localhost:8080` を開き、エージェントをテストできます。

### ステップ 5: Vertex AI Agent Engine へデプロイ

```bash
# デプロイスクリプトを実行（手順を表示）
python paper_create/deploy.py

# または、直接ADK CLIを使用
adk deploy paper_create \
  --project agent-vi-473112 \
  --location us-central1 \
  --staging-bucket gs://agent-test-0925
```

## 💬 使い方

### 基本的なワークフロー

**ステップ1: 文献調査**
```
「最新の気候変動の経済的影響に関する研究をまとめて、climate_studies_2024.md ファイルに整理してください」
```

**ステップ2: 論文構造の作成**
```
「気候変動の経済的影響に関する学術論文のアウトラインを作成してください。
以下の構成で：
1. Abstract（150語）
2. Introduction（背景、研究目的、仮説）
3. Literature Review
4. Methodology
5. Results and Discussion
6. Conclusion
7. References」
```

**ステップ3: 論文の改善**
```
「drafts/introduction.md を読み込んで、以下の観点で改善してください：
1. 学術的な文体の一貫性
2. 論理的な流れ
3. 引用の適切性
4. 文法とスタイル」
```

## 🔧 デプロイ後の確認

デプロイが完了したら、以下のURLでエージェントを確認できます：

```
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

## 🐛 トラブルシューティング

### 認証エラー

```bash
gcloud auth application-default login
```

### ストレージバケットが存在しない

```bash
gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925
```

### APIが有効化されていない

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable discoveryengine.googleapis.com
```

## 📚 追加リソース

- [ADK ドキュメント](https://google.github.io/adk-docs/)
- [Vertex AI Agent Engine](https://cloud.google.com/vertex-ai/docs/generative-ai/agent-builder)
- [Gemini API](https://ai.google.dev/)

## 📝 ライセンス

このプロジェクトはMITライセンスの下で公開されています。

---

**開発者**: Your Name  
**バージョン**: 1.0.0  
**最終更新**: 2024
