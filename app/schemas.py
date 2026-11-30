from typing import Annotated

from pydantic import AfterValidator, BaseModel, field_validator

from app.colors import DEFAULT_COLOR_CODE, validate_color_code

HexColorCode = Annotated[str, AfterValidator(validate_color_code)]


class TodoCreate(BaseModel):
    title: str
    color_code: HexColorCode = DEFAULT_COLOR_CODE

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("title must not be empty")
        return v


class TodoUpdate(BaseModel):
    title: str
    completed: bool
    color_code: HexColorCode | None = None

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("title must not be empty")
        return v


class TodoPatch(BaseModel):
    title: str | None = None
    completed: bool | None = None
    color_code: HexColorCode | None = None

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v: str | None) -> str | None:
        if v is not None and not v.strip():
            raise ValueError("title must not be empty")
        return v


class TodoResponse(BaseModel):
    id: int
    title: str
    completed: bool
    color_code: str
