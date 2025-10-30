"""デプロイされたAgent Engineのテストスクリプト

使用方法:
    python test_deployed_agent.py RESOURCE_ID
    
例:
    python test_deployed_agent.py 1234567890123456789
"""

import sys
import asyncio
from pathlib import Path
from vertexai import agent_engines

# プロジェクトのルートディレクトリをパスに追加
sys.path.insert(0, str(Path(__file__).parent))

from paper_create import settings

async def test_agent(resource_id: str):
    """デプロイされたエージェントをテスト"""
    
    # リソース名の構築
    resource_name = f"projects/{settings.GOOGLE_CLOUD_PROJECT}/locations/{settings.GOOGLE_CLOUD_LOCATION}/reasoningEngines/{resource_id}"
    
    print("=" * 60)
    print("Agent Engine テスト")
    print("=" * 60)
    print()
    print(f"Resource Name: {resource_name}")
    print()
    
    # エージェントに接続
    print("[1] エージェントに接続中...")
    remote_app = agent_engines.get(resource_name)
    print("    ✅ 接続成功")
    print()
    
    # セッションの作成
    print("[2] セッションを作成中...")
    remote_session = await remote_app.async_create_session(user_id="test_user")
    session_id = remote_session["id"]
    print(f"    ✅ セッション作成成功: {session_id}")
    print()
    
    # テストクエリの送信
    print("[3] テストクエリを送信中...")
    test_message = "こんにちは。あなたの機能について簡単に教えてください。"
    print(f"    メッセージ: {test_message}")
    print()
    
    print("[4] レスポンス:")
    print("-" * 60)
    
    async for event in remote_app.async_stream_query(
        user_id="test_user",
        session_id=session_id,
        message=test_message,
    ):
        # テキストレスポンスのみを表示
        if "content" in event and "parts" in event["content"]:
            for part in event["content"]["parts"]:
                if "text" in part:
                    print(part["text"])
    
    print("-" * 60)
    print()
    print("=" * 60)
    print("✅ テスト完了")
    print("=" * 60)
    print()

def main():
    """メイン関数"""
    if len(sys.argv) < 2:
        print("使用方法:")
        print("    python test_deployed_agent.py RESOURCE_ID")
        print()
        print("例:")
        print("    python test_deployed_agent.py 1234567890123456789")
        print()
        print("RESOURCE_ID は deploy_to_agent_engine.py の出力から取得できます。")
        sys.exit(1)
    
    resource_id = sys.argv[1]
    
    try:
        asyncio.run(test_agent(resource_id))
    except Exception as e:
        print()
        print("=" * 60)
        print("❌ エラーが発生しました")
        print("=" * 60)
        print()
        print(f"エラー内容: {e}")
        print()
        print("[確認事項]")
        print("1. RESOURCE_ID が正しいか確認")
        print("2. gcloud 認証が有効か確認")
        print("   gcloud auth application-default login")
        print("3. エージェントが正常にデプロイされているか確認")
        print()
        sys.exit(1)

if __name__ == "__main__":
    main()
