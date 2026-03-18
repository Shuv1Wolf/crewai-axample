from pydantic import BaseModel, Field


class UserTask(BaseModel):
    task: str = Field(..., min_length=5, description="User task from CLI")