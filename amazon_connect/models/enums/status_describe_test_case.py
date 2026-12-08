from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeTestCase(str, Enum):
    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusDescribeTestCaseOrStr: TypeAlias = Annotated[
    StatusDescribeTestCase | str, open_enum_validator(StatusDescribeTestCase)
]
