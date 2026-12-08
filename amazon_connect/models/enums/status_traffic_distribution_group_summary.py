from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTrafficDistributionGroupSummary(str, Enum):
    """The status of the traffic distribution group. CREATION_IN_PROGRESS means the previous
    CreateTrafficDistributionGroup operation is still in progress and has not yet completed. ACTIVE means the previous
    CreateTrafficDistributionGroup operation has succeeded. CREATION_FAILED indicates that the previous
    CreateTrafficDistributionGroup operation has failed. PENDING_DELETION means the previous
    DeleteTrafficDistributionGroup operation is still in progress and has not yet completed. DELETION_FAILED means the
    previous DeleteTrafficDistributionGroup operation has failed. UPDATE_IN_PROGRESS means the prev"""

    CREATION_IN_PROGRESS = "CREATION_IN_PROGRESS"
    ACTIVE = "ACTIVE"
    CREATION_FAILED = "CREATION_FAILED"
    PENDING_DELETION = "PENDING_DELETION"
    DELETION_FAILED = "DELETION_FAILED"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"

    __str__ = str.__str__


StatusTrafficDistributionGroupSummaryOrStr: TypeAlias = Annotated[
    StatusTrafficDistributionGroupSummary | str, open_enum_validator(StatusTrafficDistributionGroupSummary)
]
