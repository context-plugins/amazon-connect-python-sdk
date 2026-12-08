from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceIdentityResolutionJobsApi(str, Enum):
    """The status of the Identity Resolution Job. PENDING: The Identity Resolution Job is scheduled but has not started
    yet. If you turn off the Identity Resolution feature in your domain, jobs in the PENDING state are deleted.
    PREPROCESSING: The Identity Resolution Job is loading your data. FIND_MATCHING: The Identity Resolution Job is using
    the machine learning model to identify profiles that belong to the same matching group. MERGING: The Identity
    Resolution Job is merging duplicate profiles. COMPLETED: The Identity Resolution Job completed successfully.
    PARTIAL_SUCCESS: There's a system error and"""

    PENDING = "PENDING"
    PREPROCESSING = "PREPROCESSING"
    FIND_MATCHING = "FIND_MATCHING"
    MERGING = "MERGING"
    COMPLETED = "COMPLETED"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonConnectServiceIdentityResolutionJobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceIdentityResolutionJobsApi | str,
    open_enum_validator(StatusAmazonConnectServiceIdentityResolutionJobsApi),
]
