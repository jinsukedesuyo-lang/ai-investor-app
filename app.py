import streamlit as st
import os
from data_provider import save_stock_chart, get_stock_news
from ai_analyser import analyse_chart_image, get_investment_advice
# 1. ページ全体のデザイン設定
st.set_page_config(page_title="AI投資アシスタント", layout="wide", page_icon="📈")

# タイトル
st.title("🚀 AI マルチモーダル投資アシスタント")
st.markdown("数値データ（株価）と視覚情報（チャート）をAIが統合分析します。")

# 2. サイドバー（設定エリア）
st.sidebar.header("分析設定")
symbol = st.sidebar.text_input("銘柄コードを入力 (例: AAPL, TSLA, NVDA)", value="AAPL")
days = st.sidebar.slider("分析期間 (日間)", 5, 60, 20)

# ボタンが押された時の処理
if st.sidebar.button("分析を実行"):
    # 変数を初期化
    chart_path = None
    news_text = ""
    report = ""

    # 1. 計算・取得処理（ここだけステータスの箱の中に入れる）
    with st.status("AIがデータを解析中...", expanded=True) as status:
        st.write("株価データを取得中...")
        chart_path = save_stock_chart(symbol, days)
        
        st.write("最新ニュースを収集中...")
        news_text = get_stock_news(symbol)
        
        if chart_path and os.path.exists(chart_path):
            st.write("Azure AI Visionでチャートをスキャン中...")
            report = analyse_chart_image(chart_path)
            st.write("OpenAIで投資アドバイスを生成中...")
            advice = get_investment_advice(symbol, report, news_text)
            status.update(label="分析完了！", state="complete", expanded=False)
        else:
            status.update(label="エラーが発生しました", state="error")
            st.error("データ取得に失敗しました。")

    # 2. 表示処理（withの外に出すことで、ステータスが閉じても消えない）
    if chart_path and os.path.exists(chart_path):
        # 2カラムレイアウト
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.subheader("📊 直近の株価トレンド")
            st.image(chart_path, use_container_width=True)
        
        with col2:
            st.subheader("👁️ AI Visionによる目視レポート")
            st.info(report)
        
        st.divider()
        
        # ニュースセクション
        st.subheader("📰 関連ニュース")
        for line in news_text.split('\n'):
            if line.strip():
                st.write(line)
        
        st.divider()
        
        # ★OpenAIによるアドバイスセクションを追加
        st.subheader("🤖 AI投資アドバイス (LLM分析)")
        st.write(advice)
    
        # 後片付け
        os.remove(chart_path)