from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTestCase(str, Enum):
    """Indicates the test status as either SAVED or PUBLISHED."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusTestCaseOrStr: TypeAlias = Annotated[StatusTestCase | str, open_enum_validator(StatusTestCase)]
