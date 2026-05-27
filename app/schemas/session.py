from pydantic import BaseModel


class SessionCreate(BaseModel):
    procedure_name: str
    operator_name: str
    duration_minutes: int
    is_urgent: bool = False
    notes: list[str] | None = None