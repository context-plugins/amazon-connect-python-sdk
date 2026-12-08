from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReason(str, Enum):
    """The reason for the current status of the upload job. Possible reasons: VALIDATION_FAILURE: The upload job has
    encountered an error or issue and was unable to complete the profile data ingestion. INTERNAL_FAILURE: Failure
    caused from service side"""

    VALIDATION_FAILURE = "VALIDATION_FAILURE"
    INTERNAL_FAILURE = "INTERNAL_FAILURE"

    __str__ = str.__str__


StatusReasonOrStr: TypeAlias = Annotated[StatusReason | str, open_enum_validator(StatusReason)]
