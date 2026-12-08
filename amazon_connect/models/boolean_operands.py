from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .operand_one import OperandOne, OperandOneDict
from .operand_two import OperandTwo, OperandTwoDict


class BooleanOperands(SdkBaseModel):
    operand_one: OperandOne = Field(alias="operandOne")
    """Exactly one member is set."""

    operand_two: OperandTwo = Field(alias="operandTwo")
    """Exactly one member is set."""

    result: bool
    """The value of the outer rule if the condition evaluates to true."""


class BooleanOperandsDict(TypedDict):
    operand_one: OperandOneDict
    operand_two: OperandTwoDict
    result: bool
