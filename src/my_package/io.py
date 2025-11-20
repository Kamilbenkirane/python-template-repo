"""Input and output types for My Package."""

from pydantic import BaseModel


class Input(BaseModel):
    """Base class for all input models."""

    pass


class Output(BaseModel):
    """Base class for all output models."""

    pass
