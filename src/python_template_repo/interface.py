"""Base interface definition."""

from abc import ABC, abstractmethod

from pydantic import BaseModel

from .io import Input, Output


class Interface[In: Input, Out: Output](ABC, BaseModel):
    """Abstract base interface defining a standard pattern.

    This class enforces a consistent pattern across different implementations.
    """

    @abstractmethod
    def abstract_method_1(self, inputs: In) -> Out:
        """Abstract method 1.

        Args:
            inputs: The input data.

        Returns:
            The output data.
        """
        ...

    @abstractmethod
    def abstract_method_2(self, resource_id: str) -> Out | None:
        """Abstract method 2.

        Args:
            resource_id: The unique identifier.

        Returns:
            The output data if found, None otherwise.
        """
        ...
