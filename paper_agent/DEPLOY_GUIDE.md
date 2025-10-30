# 論文作成エージェント - Agent Engine デプロイガイド

## 概要

このドキュメントでは、論文作成エージェントをVertex AI Agent Engineにデプロイする手順を説明します。

## 前提条件

### 1. 必要なツール

- **Google Cloud SDK (gcloud CLI)**: インストール済みであること
- **Python 3.10以上**: ADKとの互換性のため
- **Agent Development Kit (ADK)**: インストール済みであること

### 2. Google Cloud の設定

```bash
# Google Cloud SDKのインストール確認
gcloud --version

# 認証
gcloud auth login
gcloud auth application-default login

# プロジェクトの設定
gcloud config set project agent-vi-473112
```

### 3. 必要なAPIの有効化

```bash
# Vertex AI API
gcloud services enable aiplatform.googleapis.com

# Cloud Storage API
gcloud services enable storage.googleapis.com

# Agent Builder API (Discovery Engine)
gcloud services enable discoveryengine.googleapis.com
```

### 4. ストレージバケットの作成

```bash
# バケットが存在しない場合は作成
gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925
```

## デプロイ手順

### Step 1: 環境チェック

デプロイ前に環境が正しく設定されているか確認します：

```bash
cd /home/Desktop/paper_agent
python check_env.py
```

すべての項目が✅になっていることを確認してください。

### Step 2: デプロイの実行


#### 方法1: Python SDKを使用したデプロイ（推奨）

```bash
python deploy_to_agent_engine.py
```

このスクリプトは以下を実行します：
1. Vertex AI SDKの初期化
2. AdkAppの作成（トレーシング有効）
3. Agent Engineへのデプロイ

#### 方法2: ADK CLIを使用したデプロイ

```bash
adk deploy agent_engine \
    --project=agent-vi-473112 \
    --region=us-central1 \
    --staging_bucket=gs://agent-test-0925 \
    --display_name="Paper Creation Agent" \
    paper_create
```

### Step 3: デプロイの確認

デプロイが完了すると、以下の情報が表示されます：

```
Resource Name: projects/PROJECT_NUMBER/locations/us-central1/reasoningEngines/RESOURCE_ID
```

この`RESOURCE_ID`を保存しておいてください。

### Step 4: デプロイされたエージェントの確認

Google Cloud Consoleでエージェントを確認：

```
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

## デプロイ後の使用方法

### 1. Python SDKを使用

```python
from vertexai import agent_engines

# デプロイされたエージェントに接続
remote_app = agent_engines.get("projects/PROJECT_NUMBER/locations/us-central1/reasoningEngines/RESOURCE_ID")

# セッションの作成
remote_session = await remote_app.async_create_session(user_id="user_123")

# クエリの送信
async for event in remote_app.async_stream_query(
    user_id="user_123",
    session_id=remote_session["id"],
    message="機械学習の医療応用に関する最新研究を調査してください",
):
    print(event)
```

### 2. REST APIを使用

#### セッションの作成

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/reasoningEngines/RESOURCE_ID:query" \
     -d '{
       "class_method": "async_create_session",
       "input": {
         "user_id": "user_123"
       }
     }'
```

#### クエリの送信

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/reasoningEngines/RESOURCE_ID:streamQuery?alt=sse" \
     -d '{
       "class_method": "async_stream_query",
       "input": {
         "user_id": "user_123",
         "session_id": "SESSION_ID",
         "message": "機械学習の医療応用に関する最新研究を調査してください"
       }
     }'
```

## エージェントの機能

デプロイされたエージェントは以下の3つのツールを提供します：

### 1. literature_survey
文献調査と情報収集を行います。

```python
message = "気候変動の経済的影響に関する最新研究を調査して、climate_studies_2024.md にまとめてください"
```

### 2. writing_paper
論文の構造化と執筆を行います。

```python
message = "機械学習の医療応用に関する論文のアウトラインを作成してください"
```

### 3. ai_improvement
論文の改善と仕上げ、PDF出力を行います。

```python
message = "drafts/paper_draft.md を読み込んで、学術的な文体で改善し、PDFを生成してください"
```

## トラブルシューティング

### エラー: 認証エラー

```bash
gcloud auth application-default login
```

### エラー: ストレージバケットが存在しない

```bash
gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925
```

### エラー: APIが有効化されていない

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable discoveryengine.googleapis.com
```

### エラー: 権限不足

プロジェクトに対して以下の権限が必要です：
- `roles/aiplatform.user`: Vertex AI リソースの使用
- `roles/storage.admin`: Cloud Storage バケットの管理
- `roles/discoveryengine.editor`: Agent Builder の編集

```bash
# 権限の確認
gcloud projects get-iam-policy agent-vi-473112
```

## デプロイされたエージェントの削除

不要になったエージェントを削除する場合：

```python
from vertexai import agent_engines

remote_app = agent_engines.get("RESOURCE_NAME")
remote_app.delete(force=True)
```

または gcloud CLI を使用：

```bash
gcloud ai reasoning-engines delete RESOURCE_ID \
    --project=agent-vi-473112 \
    --location=us-central1
```

## 料金について

Agent Engine の使用には以下の料金がかかります：

- **モデル使用料**: Gemini モデルの使用に応じた料金
- **Agent Engine 料金**: デプロイされたエージェントの実行時間に応じた料金
- **Cloud Storage 料金**: ステージングバケットのストレージ料金

詳細は [Vertex AI 料金ページ](https://cloud.google.com/vertex-ai/pricing) を参照してください。

## 参考リンク

- [Agent Development Kit ドキュメント](https://google.github.io/adk-docs/)
- [Vertex AI Agent Engine ドキュメント](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview)
- [Google Cloud Console](https://console.cloud.google.com/)

## サポート

問題が発生した場合は、以下を確認してください：

1. `check_env.py` を実行して環境が正しく設定されているか確認
2. Google Cloud のサービスステータスページで障害がないか確認
3. エラーメッセージを詳しく確認し、上記のトラブルシューティングを試す
