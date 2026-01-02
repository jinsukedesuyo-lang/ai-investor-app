# AI Multimodal Investor Assistant 📈

Azure AI Vision と LLM を組み合わせた、次世代型の投資判断支援アプリケーションです。
単なる数値データの羅列ではなく、株価チャート（画像）をAIが「目視」し、最新ニュースと統合して分析レポートを生成します。

## 🌟 主な機能
- **自動チャート生成**: `yfinance` を利用し、最新の株価推移を可視化。
- **AI Vision 分析**: Azure AI Vision API を用い、チャートのトレンドや主要な価格帯を画像から直接抽出。
- **最新ニュース統合**: 市場に影響を与えている最新トピックを自動収集。
- **LLM 投資アドバイス**: 画像分析結果とニュースを OpenAI (GPT-4o) で統合し、専門家視点のアドバイスを生成。
- **モダンな UI**: Streamlit を採用した、直感的でレスポンシブなダッシュボード。

## 🛠 使用技術 (Tech Stack)
- **Language**: Python 3.11.9
- **Frontend**: Streamlit
- **AI Services**: Azure AI Vision, OpenAI API
- **Data Analysis**: yfinance, Matplotlib, Pandas
- **Infrastructure**: .env による環境変数管理

## 🚀 セットアップ方法
1. リポジトリをクローン
2. 仮想環境の作成とライブラリのインストール
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt