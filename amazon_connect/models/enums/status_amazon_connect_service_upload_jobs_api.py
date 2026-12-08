from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceUploadJobsApi(str, Enum):
    """The status describing the status for the upload job. The following are Valid Values: CREATED: The upload job has
    been created, but has not started processing yet. IN_PROGRESS: The upload job is currently in progress, ingesting
    and processing the profile data. PARTIALLY_SUCCEEDED: The upload job has successfully completed the ingestion and
    processing of all profile data. SUCCEEDED: The upload job has successfully completed the ingestion and processing of
    all profile data. FAILED: The upload job has failed to complete. STOPPED: The upload job has been manually stopped
    or terminated before comple"""

    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    PARTIALLY_SUCCEEDED = "PARTIALLY_SUCCEEDED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusAmazonConnectServiceUploadJobsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceUploadJobsApi | str, open_enum_validator(StatusAmazonConnectServiceUploadJobsApi)
]
