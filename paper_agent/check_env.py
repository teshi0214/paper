"""デプロイ前の環境チェックスクリプト"""

import sys
import subprocess
from pathlib import Path

# プロジェクトのルートディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

from paper_create import settings

def check_gcloud_auth():
    """gcloud 認証の確認"""
    try:
        result = subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode == 0
    except Exception:
        return False

def check_gcloud_project():
    """gcloud プロジェクト設定の確認"""
    try:
        result = subprocess.run(
            ["gcloud", "config", "get-value", "project"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip()
    except Exception:
        return None

def check_storage_bucket():
    """ストレージバケットの存在確認"""
    try:
        bucket_name = settings.STAGING_BUCKET.replace("gs://", "")
        result = subprocess.run(
            ["gsutil", "ls", "-b", settings.STAGING_BUCKET],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode == 0
    except Exception:
        return False

def main():
    """環境チェックの実行"""
    print("=" * 60)
    print("Agent Engine デプロイ前の環境チェック")
    print("=" * 60)
    print()
    
    # 設定値の表示
    print("[1] 現在の設定値")
    print(f"    Project ID: {settings.GOOGLE_CLOUD_PROJECT}")
    print(f"    Location: {settings.GOOGLE_CLOUD_LOCATION}")
    print(f"    Staging Bucket: {settings.STAGING_BUCKET}")
    print(f"    Agent Name: {settings.AGENT_NAME}")
    print(f"    Model: {settings.DEFAULT_MODEL}")
    print()
    
    # 認証チェック
    print("[2] gcloud 認証")
    if check_gcloud_auth():
        print("    ✅ 認証済み")
    else:
        print("    ❌ 認証が必要です")
        print("    実行してください: gcloud auth application-default login")
    print()
    
    # プロジェクト設定チェック
    print("[3] gcloud プロジェクト設定")
    current_project = check_gcloud_project()
    if current_project:
        print(f"    現在のプロジェクト: {current_project}")
        if current_project == settings.GOOGLE_CLOUD_PROJECT:
            print("    ✅ 設定が一致しています")
        else:
            print("    ⚠️  設定が異なります")
            print(f"    実行してください: gcloud config set project {settings.GOOGLE_CLOUD_PROJECT}")
    else:
        print("    ❌ プロジェクトが設定されていません")
        print(f"    実行してください: gcloud config set project {settings.GOOGLE_CLOUD_PROJECT}")
    print()
    
    # ストレージバケットチェック
    print("[4] ストレージバケット")
    if check_storage_bucket():
        print("    ✅ バケットが存在します")
    else:
        print("    ❌ バケットが存在しません")
        print(f"    実行してください: gsutil mb -p {settings.GOOGLE_CLOUD_PROJECT} -l {settings.GOOGLE_CLOUD_LOCATION} {settings.STAGING_BUCKET}")
    print()
    
    # 必要なAPIの案内
    print("[5] 必要なAPIの有効化")
    print("    以下のコマンドでAPIを有効化してください:")
    print()
    print("    gcloud services enable aiplatform.googleapis.com")
    print("    gcloud services enable storage.googleapis.com")
    print("    gcloud services enable discoveryengine.googleapis.com")
    print()
    
    print("=" * 60)
    print("チェック完了")
    print("=" * 60)
    print()
    print("すべての項目が✅の場合、デプロイを実行できます:")
    print("python deploy_to_agent_engine.py")
    print()

if __name__ == "__main__":
    main()
