"""論文作成エージェントの設定"""

import os
from pathlib import Path

# プロジェクトのルートディレクトリ
PROJECT_ROOT = Path(__file__).parent.parent

# Google Cloud設定
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT", "agent-vi-473112")
GOOGLE_CLOUD_LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
GOOGLE_CLOUD_STORAGE_BUCKET = os.getenv("GOOGLE_CLOUD_STORAGE_BUCKET", "agent-test-0925")
STAGING_BUCKET = os.getenv("STAGING_BUCKET", "gs://agent-test-0925")

# Vertex AI設定
USE_VERTEX_AI = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "True").lower() == "true"

# モデル設定
DEFAULT_MODEL = "gemini-2.0-flash-exp"  # または "gemini-1.5-pro"

# エージェント設定
AGENT_NAME = "paper_create_agent"
AGENT_DESCRIPTION = "学術論文の作成を支援するAIエージェント"

# ディレクトリ設定
OUTPUT_DIRS = {
    "research_data": PROJECT_ROOT / "research_data",
    "drafts": PROJECT_ROOT / "drafts",
    "improved": PROJECT_ROOT / "improved",
    "output_pdf": PROJECT_ROOT / "output_pdf",
}

# 出力ディレクトリの作成
for dir_path in OUTPUT_DIRS.values():
    dir_path.mkdir(parents=True, exist_ok=True)


# ロギング設定
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

__all__ = [
    "GOOGLE_CLOUD_PROJECT",
    "GOOGLE_CLOUD_LOCATION",
    "GOOGLE_CLOUD_STORAGE_BUCKET",
    "STAGING_BUCKET",
    "USE_VERTEX_AI",
    "DEFAULT_MODEL",
    "AGENT_NAME",
    "AGENT_DESCRIPTION",
    "OUTPUT_DIRS",
    "LOG_LEVEL",
]
