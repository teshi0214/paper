# 🚀 Agent Engine デプロイ完了チェックリスト

このドキュメントは、論文作成エージェントをAgent Engineにデプロイするための完全なチェックリストです。

## ✅ 作成されたファイル

以下のファイルがプロジェクトに追加されました：

### デプロイ関連
- ✅ `deploy_to_agent_engine.py` - メインデプロイスクリプト（Python SDK使用）
- ✅ `check_env.py` - 環境チェックスクリプト
- ✅ `deploy_auto.sh` - ワンコマンドデプロイスクリプト（Bash）
- ✅ `test_deployed_agent.py` - デプロイ後のテストスクリプト

### ドキュメント
- ✅ `DEPLOY_GUIDE.md` - 詳細なデプロイガイド
- ✅ `QUICKSTART_DEPLOY.md` - クイックスタートガイド
- ✅ `DEPLOYMENT_SUMMARY.md` - このファイル

### 更新されたファイル
- ✅ `requirements.txt` - Agent Engine用の依存関係を追加

## 📋 デプロイ前の確認事項

### 1. Google Cloud 環境

```bash
# プロジェクトIDの確認
gcloud config get-value project
# 期待値: agent-vi-473112

# 認証状態の確認
gcloud auth application-default print-access-token
# トークンが表示されればOK
```

### 2. 必要なAPIの有効化

```bash
gcloud services list --enabled | grep -E "(aiplatform|storage|discoveryengine)"
```

期待される出力:
```
aiplatform.googleapis.com
storage.googleapis.com
discoveryengine.googleapis.com
```

### 3. ストレージバケットの確認

```bash
gsutil ls gs://agent-test-0925
```

バケットが存在しない場合はエラーが表示されます。

### 4. Python環境

```bash
# Python 3.10以上が必要
python3 --version

# 仮想環境の有効化（推奨）
cd /home/Desktop/paper_agent
source .venv/bin/activate

# 依存関係のインストール
pip install -r requirements.txt
```

## 🎯 デプロイ方法（3つの選択肢）

### オプション1: 自動デプロイ（最も簡単）

```bash
cd /home/Desktop/paper_agent
./deploy_auto.sh
```

このスクリプトは以下を自動実行します：
1. 環境チェック
2. ユーザー確認
3. デプロイ実行

### オプション2: 手動デプロイ（Python SDK）

```bash
cd /home/Desktop/paper_agent

# Step 1: 環境チェック
python3 check_env.py

# Step 2: デプロイ
python3 deploy_to_agent_engine.py

# Step 3: テスト
python3 test_deployed_agent.py YOUR_RESOURCE_ID
```

### オプション3: ADK CLI

```bash
cd /home/Desktop/paper_agent

adk deploy agent_engine \
    --project=agent-vi-473112 \
    --region=us-central1 \
    --staging_bucket=gs://agent-test-0925 \
    --display_name="Paper Creation Agent" \
    paper_create
```

## 📝 デプロイ後の確認

### 1. Resource Name の取得

デプロイ完了時に以下の形式で表示されます：

```
Resource Name: projects/PROJECT_NUMBER/locations/us-central1/reasoningEngines/RESOURCE_ID
```

**重要**: `RESOURCE_ID`（最後の数字部分）を保存してください。

### 2. Google Cloud Console で確認

以下のURLにアクセス：
```
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

### 3. デプロイされたエージェントのテスト

```bash
python3 test_deployed_agent.py YOUR_RESOURCE_ID
```

成功すると、エージェントからの応答が表示されます。

## 🔧 トラブルシューティング

### 問題: 認証エラー

```bash
# 解決方法
gcloud auth application-default login
```

### 問題: プロジェクトが設定されていない

```bash
# 解決方法
gcloud config set project agent-vi-473112
```

### 問題: APIが有効化されていない

```bash
# 解決方法
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage.googleapis.com
gcloud services enable discoveryengine.googleapis.com
```

### 問題: バケットが存在しない

```bash
# 解決方法
gsutil mb -p agent-vi-473112 -l us-central1 gs://agent-test-0925
```

### 問題: デプロイが失敗する

1. `check_env.py` を実行して全ての項目が✅になっているか確認
2. エラーメッセージを確認
3. `DEPLOY_GUIDE.md` の詳細なトラブルシューティングを参照

## 💡 使用方法

### Python SDKでの使用

```python
from vertexai import agent_engines
import asyncio

async def use_agent():
    # エージェントに接続
    resource_name = "projects/PROJECT_NUMBER/locations/us-central1/reasoningEngines/RESOURCE_ID"
    remote_app = agent_engines.get(resource_name)
    
    # セッション作成
    session = await remote_app.async_create_session(user_id="user_123")
    
    # クエリ送信
    async for event in remote_app.async_stream_query(
        user_id="user_123",
        session_id=session["id"],
        message="機械学習の医療応用に関する最新研究を調査してください",
    ):
        if "content" in event and "parts" in event["content"]:
            for part in event["content"]["parts"]:
                if "text" in part:
                    print(part["text"])

# 実行
asyncio.run(use_agent())
```

### REST APIでの使用

```bash
# 環境変数の設定
export PROJECT_ID=agent-vi-473112
export LOCATION=us-central1
export RESOURCE_ID=YOUR_RESOURCE_ID

# セッション作成
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/reasoningEngines/${RESOURCE_ID}:query" \
     -d '{"class_method": "async_create_session", "input": {"user_id": "user_123"}}'

# クエリ送信（SESSION_IDを上記レスポンスから取得）
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/reasoningEngines/${RESOURCE_ID}:streamQuery?alt=sse" \
     -d '{
       "class_method": "async_stream_query",
       "input": {
         "user_id": "user_123",
         "session_id": "SESSION_ID",
         "message": "機械学習の医療応用に関する最新研究を調査してください"
       }
     }'
```

## 🎓 エージェントの機能

デプロイされたエージェントは以下の3つのツールを提供：

1. **literature_survey** - 文献調査と情報収集
2. **writing_paper** - 論文の構造化と執筆
3. **ai_improvement** - 論文の改善とPDF出力

使用例:
```
"気候変動の経済的影響に関する最新研究を調査して、climate_studies_2024.md にまとめてください"
```

## 📊 料金について

- **Gemini 2.0 Flash モデル**: 使用量に応じた従量課金
- **Agent Engine**: 実行時間に応じた課金
- **Cloud Storage**: ステージングバケットのストレージ料金

詳細: https://cloud.google.com/vertex-ai/pricing

## 🗑️ エージェントの削除

不要になった場合:

```python
from vertexai import agent_engines

remote_app = agent_engines.get("RESOURCE_NAME")
remote_app.delete(force=True)
```

または:

```bash
gcloud ai reasoning-engines delete RESOURCE_ID \
    --project=agent-vi-473112 \
    --location=us-central1
```

## 📚 参考リンク

- [Agent Development Kit ドキュメント](https://google.github.io/adk-docs/)
- [Vertex AI Agent Engine](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview)
- [Google Cloud Console](https://console.cloud.google.com/)

## ✅ デプロイ完了チェック

デプロイが正常に完了したら、以下をチェック：

- [ ] `deploy_to_agent_engine.py` の実行が成功
- [ ] Resource Name が表示された
- [ ] RESOURCE_ID を保存した
- [ ] `test_deployed_agent.py` でテストが成功
- [ ] Google Cloud Console でエージェントを確認
- [ ] Python SDK または REST API で動作確認

全てチェックできたら、Agent Engineへのデプロイは完了です！🎉

## 🆘 サポート

問題が発生した場合：

1. `DEPLOY_GUIDE.md` の詳細なトラブルシューティングを参照
2. `check_env.py` で環境を再確認
3. Google Cloud のサービスステータスを確認
4. エラーメッセージをGoogle検索

---

**次のステップ**: 実際のユースケースでエージェントを使用してみましょう！
