def calculate_deal_score(market_price: float, listing_price: float) -> float:
    # 割引額の計算: discount = market_price - listing_price
    discount = market_price - listing_price
    if discount <= 0:
        return 0.0
    
    # 相対的な割引率に基づくスコア化 (上限100)
    discount_ratio = discount / market_price
    score = min(100.0, discount_ratio * 200) # 例: 50%オフでスコア100
    return round(score, 2)

def calculate_buy_score(deal_score: float, condition_score: float, authenticity: float, is_genuine: bool) -> float:
    # ペナルティロジック
    if not is_genuine:
        return 0.0
        
    # buy_score = deal_score * 0.5 + condition_score * 0.3 + authenticity * 0.2
    buy_score = (deal_score * 0.5) + (condition_score * 0.3) + (authenticity * 0.2)
    return round(buy_score, 2)

def get_decision_label(buy_score: float) -> str:
    if buy_score >= 85:
        return 'BUY'
    elif buy_score >= 70:
        return 'GOOD DEAL'
    elif buy_score >= 50:
        return 'CAUTION'
    else:
        return 'AVOID'
