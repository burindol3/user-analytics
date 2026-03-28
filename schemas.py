from pydantic import BaseModel

class UserActionCreate(BaseModel):
    user_id: int
    action_type: str
    target_id: int
    category: str