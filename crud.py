from sqlalchemy.orm import Session
import models
from sqlalchemy import text

def create_user_action(db: Session, action):

    db_action = models.UserActionLog(
        user_id = action.user_id,
        action_type = action.action_type,
        target_id = action.target_id,
        category = action.category
    )

    db.add(db_action)
    db.commit()
    db.refresh(db_action)

    return db_action

def get_popular_items(db: Session):
    result = db.execute(text("""
        SELECT target_id,
            COUNT(*) as views
        FROM user_action_log
        WHERE action_type = 'view'
        GROUP BY target_id
        ORDER BY views DESC
        LIMIT 10
    """))

    rows =  result.fetchall()

    popular_items = []
    for row in rows:
        popular_items.append({
            "target_id": row[0],
            "views": row[1]
        })
    return popular_items

def get_category_stats(db: Session):
    result = db.execute(text("""
        SELECT category,
            COUNT(*) as views
        FROM user_action_log
        WHERE action_type = 'view'
        GROUP BY category
        ORDER BY views DESC;
    """))

    rows = result.fetchall()

    category_stats = []
    for row in rows:
        category_stats.append({
            "category": row[0],
            "views": row[1]
        })
    return category_stats

def get_user_activity(db: Session):
    result = db.execute(text("""
        SELECT user_id,
            COUNT(*) as actions
        FROM user_action_log
        GROUP BY user_id
        ORDER BY actions DESC
        LIMIT 10;
    """))

    rows = result.fetchall()

    user_stats = []
    for row in rows:
        user_stats.append({
            "user_id": row[0],
            "actions": row[1]
        })
    return user_stats

def get_conversion_rate(db: Session):
    result = db.execute(text("""
        SELECT
            SUM(CASE WHEN action_type='view' THEN 1 ELSE 0 END) as views,
            SUM(CASE WHEN action_type='click' THEN 1 ELSE 0 END) as clicks,
            SUM(CASE WHEN action_type='purchase' THEN 1 ELSE 0 END) as purchases
        FROM user_action_log
    """))

    row = result.fetchone()

    views = row[0] or 0
    clicks = row[1] or 0
    purchases = row[2] or 0

    click_rate = (clicks / views) if views > 0 else 0
    purchase_rate = (purchases / clicks) if clicks > 0 else 0

    return {
        "views": views,
        "clicks": clicks,
        "purchase": purchases,
        "click_rate": round(click_rate, 3),
        "purchase_rate": round(purchase_rate, 3)
    }

def get_funnel_stats(db: Session):
    result = db.execute(text("""
        SELECT
            SUM(CASE WHEN action_type='view' THEN 1 ELSE 0 END) as views,
            SUM(CASE WHEN action_type='click' THEN 1 ELSE 0 END) as clicks,
            SUM(CASE WHEN action_type='purchase' THEN 1 ELSE 0 END) as purchases
        FROM user_action_log
    """))

    row = result.fetchone()

    views = row[0] or 0
    clicks = row[1] or 0
    purchases = row[2] or 0

    return {
        "views": views,
        "clicks": clicks,
        "purchases": purchases,
        "drop_view_to_click": views - clicks,
        "drop_click_to_purchase": clicks - purchases
    }

def get_recommendation(db: Session, user_id: int):
    # 유저가 가장 많이 본 카테고리 찾기
    result = db.execute(text("""
        SELECT category
        FROM user_action_log
        WHERE user_id = :user_id
        GROUP BY category
        ORDER BY COUNT(*) DESC
        LIMIT 1
    """), {"user_id": user_id})

    row = result.fetchone()

    if not row:
        return {"message": "No data for this user"}
    
    favorite_category = row[0]
    # 해당 카테고리에서 인기 콘텐츠 추천
    result = db.execute(text("""
        SELECT target_id, COUNT(*) as views
        FROM user_action_log
        WHERE category = :category
        GROUP BY target_id
        ORDER BY views DESC
        LIMIT 5
    """), {"category": favorite_category})

    rows = result.fetchall()

    recommendations = []
    for r in rows:
        recommendations.append({
            "target_id": r[0],
            "views": r[1]
        })
    return {
        "favorite_category": favorite_category,
        "recommendations": recommendations
    }

def get_similar_user_recommedation(db: Session, user_id: int):

    result = db.execute(text("""
        SELECT target_id, COUNT(*) as score
        FROM user_action_log
        WHERE user_id IN (
            SELECT user_id
            FROM user_action_log
            WHERE target_id IN (
                SELECT target_id
                FROM user_action_log
                WHERE user_id = :user_id)
        )
        AND target_id NOT IN (
            SELECT target_id
            FROM user_action_log
            WHERE user_id = :user_id)
        GROUP BY target_id
        ORDER BY score DESC
        LIMIT 5
    """), {"user_id": user_id})

    rows = result.fetchall()

    recommendation = []
    for r in rows:
        recommendation.append({
            "target_id": r[0],
            "score": r[1]
        })       
        return recommendation