from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusConditionTestCaseSearchCriteria(str, Enum):
    """The status of the test case."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusConditionTestCaseSearchCriteriaOrStr: TypeAlias = Annotated[
    StatusConditionTestCaseSearchCriteria | str, open_enum_validator(StatusConditionTestCaseSearchCriteria)
]
