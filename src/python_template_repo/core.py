"""Core data models."""

from enum import StrEnum

from pydantic import BaseModel, Field


class CoreEnum(StrEnum):
    """Core enumeration example."""

    OPTION_A = "option_a"
    OPTION_B = "option_b"


class CoreModel(BaseModel):
    """Core model example."""

    id: str = Field(description="Unique identifier")
    str_field: str = Field(description="String field example")
    int_field: int = Field(default=0, description="Integer field example")
    enum_field: CoreEnum = Field(
        default=CoreEnum.OPTION_A, description="Enum field example"
    )
