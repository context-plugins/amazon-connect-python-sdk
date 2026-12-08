from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAmazonConnectServiceContactEvaluationsApi(str, Enum):
    """The operator to be used to be applied to operands if more than one provided."""

    OR = "OR"
    AND = "AND"

    __str__ = str.__str__


OperatorAmazonConnectServiceContactEvaluationsApiOrStr: TypeAlias = Annotated[
    OperatorAmazonConnectServiceContactEvaluationsApi | str,
    open_enum_validator(OperatorAmazonConnectServiceContactEvaluationsApi),
]
