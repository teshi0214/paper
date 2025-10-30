# Agent Engine デプロイ - クイックスタート

このガイドでは、最速でAgent Engineにデプロイする手順を説明します。

## 前提条件

✅ ADK WEBでの動作確認済み
✅ Google Cloud プロジェクト: `agent-vi-473112`
✅ ロケーション: `us-central1`
✅ ステージングバケット: `gs://agent-test-0925`

## デプロイ手順（3ステップ）

### Step 1: 環境チェック

```bash
cd /home/Desktop/paper_agent
python check_env.py
```

**期待される出力:**
```
[1] 現在の設定値
    Project ID: agent-vi-473112
    Location: us-central1
    Staging Bucket: gs://agent-test-0925
    Agent Name: paper_create_agent
    Model: gemini-2.0-flash-exp

[2] gcloud 認証
    ✅ 認証済み

[3] gcloud プロジェクト設定
    現在のプロジェクト: agent-vi-473112
    ✅ 設定が一致しています

[4] ストレージバケット
    ✅ バケットが存在します
```

**問題がある場合:**

```bash
# 認証
gcloud auth application-default login

# プロジェクト設定
gcloud config set project agent-vi-473112

# バケット作成（必要な場合）
gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925

# API有効化
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable discoveryengine.googleapis.com
```

### Step 2: デプロイ実行

```bash
python deploy_to_agent_engine.py
```

**期待される出力:**
```
============================================================
論文作成エージェントのデプロイを開始します
============================================================

[1] Vertex AI の初期化...
    Project: agent-vi-473112
    Location: us-central1
    Staging Bucket: gs://agent-test-0925

[2] AdkApp の作成...
    ✓ AdkApp 作成完了

[3] Agent Engine へのデプロイ中...
    ※ この処理には数分かかる場合があります

============================================================
✅ デプロイ完了！
============================================================

Resource Name: projects/123456789/locations/us-central1/reasoningEngines/9876543210

Agent Engine のURL:
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

**重要:** `Resource Name` の最後の数字（例: `9876543210`）が `RESOURCE_ID` です。これを保存してください。

### Step 3: テスト

```bash
python test_deployed_agent.py YOUR_RESOURCE_ID
```

例:
```bash
python test_deployed_agent.py 9876543210
```

**期待される出力:**
```
============================================================
Agent Engine テスト
============================================================

Resource Name: projects/123456789/locations/us-central1/reasoningEngines/9876543210

[1] エージェントに接続中...
    ✅ 接続成功

[2] セッションを作成中...
    ✅ セッション作成成功: 4857885913439920384

[3] テストクエリを送信中...
    メッセージ: こんにちは。あなたの機能について簡単に教えてください。

[4] レスポンス:
------------------------------------------------------------
こんにちは！私は学術論文作成を支援する専門AIエージェントです。

以下の3つの主要な機能を提供しています：

1. **文献調査（Literature Survey）**
   - 最新の学術情報の自動取得
   - 構造化されたレビューファイルの生成
   ...
------------------------------------------------------------

============================================================
✅ テスト完了
============================================================
```

## 完了！

これでAgent Engineへのデプロイが完了しました。

## 次のステップ

### Google Cloud Consoleで確認

デプロイ時に表示されたURLにアクセス:
```
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

### Python SDKで使用

```python
from vertexai import agent_engines

# エージェントに接続
remote_app = agent_engines.get("projects/PROJECT_NUMBER/locations/us-central1/reasoningEngines/RESOURCE_ID")

# セッション作成
remote_session = await remote_app.async_create_session(user_id="your_user_id")

# クエリ送信
async for event in remote_app.async_stream_query(
    user_id="your_user_id",
    session_id=remote_session["id"],
    message="機械学習の医療応用に関する最新研究を調査してください",
):
    print(event)
```

### REST APIで使用

```bash
# セッション作成
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/reasoningEngines/RESOURCE_ID:query" \
     -d '{"class_method": "async_create_session", "input": {"user_id": "user_123"}}'

# クエリ送信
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

## トラブルシューティング

詳細なトラブルシューティングは `DEPLOY_GUIDE.md` を参照してください。

### よくある問題

1. **認証エラー**
   ```bash
   gcloud auth application-default login
   ```

2. **バケットが存在しない**
   ```bash
   gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925
   ```

3. **APIが有効化されていない**
   ```bash
   gcloud services enable aiplatform.googleapis.com
   gcloud services enable storage.googleapis.com
   gcloud services enable discoveryengine.googleapis.com
   ```

## 料金について

- モデル使用料: Gemini 2.0 Flash の使用に応じた料金
- Agent Engine 料金: デプロイされたエージェントの実行時間に応じた料金
- Cloud Storage 料金: ステージングバケットのストレージ料金

詳細: https://cloud.google.com/vertex-ai/pricing
