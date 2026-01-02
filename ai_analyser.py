import os
from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
from openai import OpenAI

# .envファイルから環境変数を読み込む
load_dotenv()

# デバッグ用の確認（確認したら後で消してください）
test_key = os.environ.get("VISION_KEY")
test_endpoint = os.environ.get("VISION_ENDPOINT")
print(f"DEBUG: Key exists: {bool(test_key)}")
print(f"DEBUG: Endpoint: {test_endpoint}")

def analyse_chart_image(image_path):
    """
    Azure AI Visionを使ってチャートを画像分析する
    """
    endpoint = os.environ.get("VISION_ENDPOINT")
    key = os.environ.get("VISION_KEY")

    if not endpoint or not key:
        return "Error: API設定が見つかりません"
    
    #クライアントの作成
    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )

    #ローカルの画像ファイルを開いて分析
    with open(image_path, "rb") as f:
        image_data = f.read()
    
    try:
        result = client.analyze(
            image_data=image_data,
            visual_features=[VisualFeatures.CAPTION, VisualFeatures.READ],
            gender_neutral_caption=True
        )

        analysis_text = ""
        if result.caption:
            analysis_text += f"【概要】: {result.caption.text}\n"
        
        #OCRで読み取ったテキスト（株価の数字など）を抽出
        if result.read:
            words = [word.text for block in result.read.blocks for line in block.lines for word in line.words]
            analysis_text += f"【検出されたワード】: {', '.join(words[:10])}..."#最初の10語程度

        return analysis_text
    
    except Exception as e:
        return f"分析エラー: {str(e)}"
    
def get_investment_advice(symbol, chart_report, news_text):
    """
    OpenAIを使って、チャート分析とニュースから投資アドバイスを生成する
    """
    client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

    #AIへの指示（プロンプト）
    prompt = f"""
    あなたはプロの投資コンサルタントです。以下の情報を基に、{symbol}についての投資アドバイスを日本語で作成してください。
    【株価チャートの分析結果（Azure AI Visionによる抽出）】:
    {chart_report}
    
    【最新ニュース】:
    {news_text}
    
    【出力ルール】:
    1. 現在の市場心理（ポジティブかネガティブか）を判断してください。
    2. チャートとニュースの整合性を分析してください。
    3. 今後の見通しと、投資家が注意すべき点を3項目で簡潔にまとめてください。
    4. 「これは投資助言ではなく、最終判断は自己責任であること」という免責事項を必ず含めてください。
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"OpenAI分析エラー: {str(e)}" 