from pydantic import BaseModel, Field


class SessionCreate(BaseModel):
    procedure_name: str = Field(..., min_length=1,max_length=200)
    operator_name: str = Field(..., min_length=1,max_length=100)
    duration_minutes: int = Field(..., ge=1,le=1440)
    is_urgent: bool = False
    notes: list[str] | None = Field(default=None, max_length=20)