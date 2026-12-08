from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContactInteractionTypeListEvaluationFormAiVersions(str, Enum):
    AGENT = "AGENT"
    AUTOMATED = "AUTOMATED"
    CUSTOMER = "CUSTOMER"

    __str__ = str.__str__


ContactInteractionTypeListEvaluationFormAiVersionsOrStr: TypeAlias = Annotated[
    ContactInteractionTypeListEvaluationFormAiVersions | str,
    open_enum_validator(ContactInteractionTypeListEvaluationFormAiVersions),
]
