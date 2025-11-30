from decimal import Decimal
from bot.services.db import SessionLocal, User
def credit_balance(tg_id: int, amount):
    session = SessionLocal()
    user = session.query(User).filter(User.tg_id == tg_id).first()
    if not user:
        session.close()
        return False
    user.balance = (user.balance or 0) + Decimal(amount)
    session.commit()
    session.close()
    return True

def add_referral(referrer_tg_id: int, referred_tg_id: int, reward_amount=0.5):
    session = SessionLocal()
    try:
        user = session.query(User).filter(User.tg_id == referrer_tg_id).first()
        if user:
            user.balance = (user.balance or 0) + Decimal(reward_amount)
            session.commit()
    finally:
        session.close()
