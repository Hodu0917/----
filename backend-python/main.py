from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. 뉴스 이벤트 리스트 (호재, 악재 정의)
NEWS_EVENTS = [
    {"type": "good", "text": "역대급 실적 발표! 어닝 서프라이즈", "min": 10, "max": 30},
    {"type": "good", "text": "글로벌 대기업과 초대형 계약 체결", "min": 15, "max": 40},
    {"type": "bad", "text": "CEO 횡령 혐의로 구속... 주가 폭락 우려", "min": -40, "max": -15},
    {"type": "bad", "text": "신제품 치명적 결함 발견, 전량 리콜 사태", "min": -30, "max": -10},
    {"type": "neutral", "text": "무난한 분기 실적, 시장은 관망세", "min": -5, "max": 5},
    {"type": "good", "text": "파격적인 배당금 지급 발표", "min": 5, "max": 25},
    {"type": "bad", "text": "경쟁사의 가격 후려치기에 점유율 반토막", "min": -25, "max": -5},
]

# 2. 특정 턴에 어떤 뉴스가 터질지 결정하는 함수
def get_news_for_turn(turn):
    if turn < 1:
        return None
    # 턴 숫자를 시드로 사용하여 뉴스가 변하지 않게 고정
    random.seed(f"news_{turn}")
    
    # 30% 확률로 뉴스가 안 나올 수도 있음
    if random.random() < 0.3:
        return None
        
    target_stock = random.choice(["A사", "B사", "C사", "D사", "E사", "전체"])
    news_item = random.choice(NEWS_EVENTS)
    return {"target": target_stock, "news": news_item}

def calculate_price(stock_code, turn):
    if turn < 1:
        return 100000  # 0턴(시작 전) 기본가는 10만 원
    
    base_price = 100000
    current_price = base_price
    
    # 누적 변동을 시뮬레이션하기 위해 1턴부터 현재 턴까지 가격 계산
    for t in range(1, turn + 1):
        random.seed(f"{stock_code}_{t}")
        
        # 기본 변동폭
        min_fluctuation = -15
        max_fluctuation = 20
        
        # 3. 해당 턴에 뉴스가 있다면 변동폭(확률) 조작
        news_data = get_news_for_turn(t)
        if news_data and (news_data["target"] == stock_code or news_data["target"] == "전체"):
            min_fluctuation = news_data["news"]["min"]
            max_fluctuation = news_data["news"]["max"]
            
        fluctuation_percent = random.randint(min_fluctuation, max_fluctuation)
        current_price = current_price * (1 + fluctuation_percent / 100)
        
        # 4. 상한선(10배: 1,000,000) 및 하한선(1,000) 설정
        current_price = max(1000, min(1000000, current_price))
        
    return int(current_price)

@app.get("/prices")
def get_all_prices(turn: int = 1):
    stocks = ["A사", "B사", "C사", "D사", "E사"]
    result = []
    
    for stock in stocks:
        current = calculate_price(stock, turn)
        prev = calculate_price(stock, turn - 1)
        
        # 등락률 계산
        change_percent = ((current - prev) / prev) * 100 if prev > 0 else 0
        
        result.append({
            "stock_code": stock,
            "price": current,
            "prev_price": prev,
            "change_percent": round(change_percent, 2)
        })
        
    # 5. 프론트엔드(UI)에 띄워줄 뉴스 메시지 생성
    current_news = get_news_for_turn(turn)
    news_message = "오늘은 특별한 뉴스가 없습니다."
    
    if current_news:
        target = current_news["target"]
        text = current_news["news"]["text"]
        if target == "전체":
            news_message = f"[시장 전체] {text}"
        else:
            news_message = f"[{target}] {text}"
            
    return {
        "turn": turn, 
        "stocks": result, 
        "news": news_message # <- 여기에 뉴스가 담겨서 프론트로 넘어갑니다!
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)