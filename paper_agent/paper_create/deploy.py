"""Vertex AI Agent Engineへのデプロイスクリプト

このスクリプトは論文作成エージェントをVertex AI Agent Engineにデプロイします。
"""

import sys
from pathlib import Path

# 親ディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent))

from paper_create import settings


def deploy_to_vertex_ai():
    """Vertex AI Agent Engineへのデプロイ手順を表示"""
    
    print("=" * 60)
    print("論文作成エージェントのデプロイ")
    print("=" * 60)
    print()
    
    print("[1] 前提条件の確認")
    print("  以下が完了していることを確認してください:")
    print("  ✓ Google Cloud SDK (gcloud) がインストール済み")
    print("  ✓ ADK (Agent Development Kit) がインストール済み")
    print("  ✓ 認証が完了している")
    print()
    print("  認証の確認:")
    print("    gcloud auth login")
    print("    gcloud auth application-default login")
    print(f"    gcloud config set project {settings.GOOGLE_CLOUD_PROJECT}")
    print()
    
    print("[2] 環境変数の確認")
    print("  .env ファイルの設定:")
    print(f"    GOOGLE_CLOUD_PROJECT={settings.GOOGLE_CLOUD_PROJECT}")
    print(f"    GOOGLE_CLOUD_LOCATION={settings.GOOGLE_CLOUD_LOCATION}")
    print(f"    GOOGLE_CLOUD_STORAGE_BUCKET={settings.GOOGLE_CLOUD_STORAGE_BUCKET}")
    print(f"    STAGING_BUCKET={settings.STAGING_BUCKET}")
    print()
    
    print("[3] ローカルでのテスト（推奨）")
    print("  デプロイ前にローカルでエージェントをテストしてください:")
    
    agent_dir = Path(__file__).parent
    print(f"    adk web {agent_dir}")
    print("  または")
    print(f"    cd {agent_dir.parent}")
    print("    adk web paper_create")
    print()
    print("  ブラウザで http://localhost:8080 を開いてテストできます")
    print()
    
    print("[4] Vertex AI Agent Engine へのデプロイ")
    print("  以下のコマンドでデプロイを実行:")
    print()
    print(f"    adk deploy {agent_dir} \\")
    print(f"      --project {settings.GOOGLE_CLOUD_PROJECT} \\")
    print(f"      --location {settings.GOOGLE_CLOUD_LOCATION} \\")
    print(f"      --staging-bucket {settings.STAGING_BUCKET}")
    print()
    print("  または、親ディレクトリから:")
    print(f"    cd {agent_dir.parent}")
    print(f"    adk deploy paper_create \\")
    print(f"      --project {settings.GOOGLE_CLOUD_PROJECT} \\")
    print(f"      --location {settings.GOOGLE_CLOUD_LOCATION} \\")
    print(f"      --staging-bucket {settings.STAGING_BUCKET}")
    print()
    
    print("[5] デプロイ後の確認")
    print("  デプロイが完了したら、以下のURLでエージェントを確認できます:")
    print(f"  https://console.cloud.google.com/gen-app-builder/locations/{settings.GOOGLE_CLOUD_LOCATION}/agents?project={settings.GOOGLE_CLOUD_PROJECT}")
    print()
    
    print("[6] エージェントの使用方法")
    print("  デプロイされたエージェントは以下の方法で使用できます:")
    print("  - Agent Builder コンソール (Web UI)")
    print("  - REST API")
    print("  - Python SDK (google-cloud-aiplatform)")
    print()
    print("[7] トラブルシューティング")
    print()
    print("  エラーが発生した場合:")
    print()
    print("  1. 認証エラー:")
    print("     gcloud auth application-default login")
    print()
    print("  2. ストレージバケットが存在しない:")
    print(f"     gsutil mb -p {settings.GOOGLE_CLOUD_PROJECT} -l {settings.GOOGLE_CLOUD_LOCATION} {settings.STAGING_BUCKET}")
    print()
    print("  3. API が有効化されていない:")
    print("     以下のAPIを有効化してください:")
    print("     - Vertex AI API")
    print("     - Cloud Storage API")
    print("     - Agent Builder API")
    print()
    print("     gcloud services enable aiplatform.googleapis.com")
    print("     gcloud services enable storage.googleapis.com")
    print("     gcloud services enable discoveryengine.googleapis.com")
    print()
    
    print("=" * 60)
    print("✅ デプロイ準備完了！")
    print("=" * 60)
    print()
    print("上記のコマンドを実行してデプロイを開始してください。")
    print()


def main():
    """メイン関数"""
    try:
        deploy_to_vertex_ai()
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
