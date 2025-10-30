"""Vertex AI Agent Engineへのデプロイスクリプト"""

import sys
from pathlib import Path
import vertexai
from vertexai import agent_engines

# プロジェクトのルートディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

# settings から設定を読み込み
from paper_create import settings
from paper_create.agent import root_agent

def deploy_agent():
    """エージェントをVertex AI Agent Engineにデプロイ"""
    
    print("=" * 60)
    print("論文作成エージェントのデプロイを開始します")
    print("=" * 60)
    print()
    
    # Vertex AI の初期化
    print("[1] Vertex AI の初期化...")
    print(f"    Project: {settings.GOOGLE_CLOUD_PROJECT}")
    print(f"    Location: {settings.GOOGLE_CLOUD_LOCATION}")
    print(f"    Staging Bucket: {settings.STAGING_BUCKET}")
    print()
    
    vertexai.init(
        project=settings.GOOGLE_CLOUD_PROJECT,
        location=settings.GOOGLE_CLOUD_LOCATION,
        staging_bucket=settings.STAGING_BUCKET,
    )
    
    # AdkApp の作成
    print("[2] AdkApp の作成...")
    adk_app = agent_engines.AdkApp(
        agent=root_agent,
        enable_tracing=True,
    )
    print("    ✓ AdkApp 作成完了")
    print()
    
    # Agent Engine へのデプロイ
    print("[3] Agent Engine へのデプロイ中...")
    print("    ※ この処理には数分かかる場合があります")
    print()
    
    remote_app = agent_engines.create(
        agent_engine=adk_app,
        extra_packages=[
            "./paper_create",
        ],
        requirements=[
            "google-cloud-aiplatform[adk,agent_engines]>=1.111",
            "google-adk",
        ],
    )
    
    print()
    print("=" * 60)
    print("✅ デプロイ完了！")
    print("=" * 60)
    print()
    print(f"Resource Name: {remote_app.resource_name}")
    print()
    print("Agent Engine のURL:")
    resource_parts = remote_app.resource_name.split("/")
    project_id = resource_parts[1]
    location = resource_parts[3]
    print(f"https://console.cloud.google.com/gen-app-builder/locations/{location}/agents?project={project_id}")
    print()
    print("[次のステップ]")
    print("1. 上記のURLにアクセスしてエージェントを確認")
    print("2. セッションを作成してテスト")
    print("3. REST API または Python SDK で利用")
    print()

def main():
    """メイン関数"""
    try:
        deploy_agent()
    except Exception as e:
        print()
        print("=" * 60)
        print("❌ デプロイ中にエラーが発生しました")
        print("=" * 60)
        print()
        print(f"エラー内容: {e}")
        print()
        print("[トラブルシューティング]")
        print()
        print("1. 認証を確認:")
        print("   gcloud auth application-default login")
        print()
        print("2. プロジェクトを設定:")
        print(f"   gcloud config set project {settings.GOOGLE_CLOUD_PROJECT}")
        print()
        print("3. 必要なAPIを有効化:")
        print("   gcloud services enable aiplatform.googleapis.com")
        print("   gcloud services enable storage.googleapis.com")
        print("   gcloud services enable discoveryengine.googleapis.com")
        print()
        print("4. ストレージバケットを作成:")
        print(f"   gsutil mb -p {settings.GOOGLE_CLOUD_PROJECT} -l {settings.GOOGLE_CLOUD_LOCATION} {settings.STAGING_BUCKET}")
        print()
        sys.exit(1)

if __name__ == "__main__":
    main()
