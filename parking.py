FREE_HOURS = 2
RATE = 8
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_fee(hours):
    '''
        ۱۵۸-برای محاسبه هزینه پارکینگ که دوساعت اول رایگان است و از ساعت سوم به بعد ۸ یورو هزینه میدهد 
        که نهایت از ۴۰ یورو بیشتر نمیدهد
        ورودی : ۳
        خروجی : ۸
    
    
    '''
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee

def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if "" in code:
        return False
    return True