from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceEvaluationFormsApi(str, Enum):
    """The status of the evaluation form."""

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusAmazonConnectServiceEvaluationFormsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceEvaluationFormsApi | str,
    open_enum_validator(StatusAmazonConnectServiceEvaluationFormsApi),
]
