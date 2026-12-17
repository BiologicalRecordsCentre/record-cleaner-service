from typing import Optional, List, Annotated
from pydantic import BaseModel, Field

from app.utility.sref import Sref


class Validate(BaseModel):
    id: Annotated[str, Field(min_length=1, pattern=r".*\S.*")] | int
    name: Optional[str] = None
    tvk: Optional[str] = None
    date: str
    sref: Sref
    vc: Optional[str | int] = None


class Validated(Validate):
    preferred_tvk: Optional[str] = None
    result: str = 'pass'
    messages: List[str] = Field(default_factory=list)
