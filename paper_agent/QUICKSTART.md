# 🚀 クイックスタートガイド

## 1. セットアップ（5分）

### 依存パッケージのインストール
```bash
pip install google-adk google-cloud-aiplatform python-dotenv
```

### Google Cloud認証
```bash
gcloud auth login
gcloud auth application-default login
gcloud config set project agent-vi-473112
```

## 2. ローカルテスト（2分）

### オプション A: テストスクリプトを実行
```bash
cd /Users/teshigawaraosamutaira/Desktop/paper_agent
python test_agent.py
```

### オプション B: Web UIで対話的にテスト
```bash
adk web paper_create
```
ブラウザで http://localhost:8080 を開く

## 3. Vertex AI へデプロイ（3分）

### デプロイ手順を確認
```bash
python paper_create/deploy.py
```

### 実際にデプロイ
```bash
adk deploy paper_create \
  --project agent-vi-473112 \
  --location us-central1 \
  --staging-bucket gs://agent-test-0925
```

## 4. デプロイ後の確認

### Agent Builder コンソールで確認
```
https://console.cloud.google.com/gen-app-builder/locations/us-central1/agents?project=agent-vi-473112
```

## 🎯 使用例

### 例1: 文献調査
```
「最新のAI倫理に関する研究をまとめて、ai_ethics_2024.md に整理してください」
```

### 例2: 論文アウトライン作成
```
「AIの医療応用に関する論文のアウトラインを作成してください。
Abstract、Introduction、Methodology、Results、Conclusionを含めてください」
```

### 例3: 論文改善
```
「drafts/introduction.md を読み込んで、学術的な文体と論理的な流れを改善してください」
```

## ⚠️ トラブルシューティング

### エラー: 認証に失敗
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

## 📞 サポート

問題が発生した場合は、以下を確認してください:
1. Python 3.9以上がインストールされているか
2. Google Cloud SDKがインストールされているか
3. 認証が完了しているか
4. `.env` ファイルの設定が正しいか

---

**準備完了！デプロイを開始してください 🚀**
