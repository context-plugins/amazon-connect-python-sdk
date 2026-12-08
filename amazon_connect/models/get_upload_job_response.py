from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_upload_jobs_api import StatusAmazonConnectServiceUploadJobsApiOrStr
from .enums.status_reason import StatusReasonOrStr
from .object_type_field import ObjectTypeField, ObjectTypeFieldDict
from .results_summary import ResultsSummary, ResultsSummaryDict


class GetUploadJobResponse(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The unique identifier of the upload job."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The unique name of the upload job. Could be a file name to identify the upload job."""

    status: Optional[StatusAmazonConnectServiceUploadJobsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status describing the status for the upload job. The following are Valid Values: CREATED: The upload job has
    been created, but has not started processing yet. IN_PROGRESS: The upload job is currently in progress, ingesting
    and processing the profile data. PARTIALLY_SUCCEEDED: The upload job has successfully completed the ingestion and
    processing of all profile data. SUCCEEDED: The upload job has successfully completed the ingestion and processing of
    all profile data. FAILED: The upload job has failed to complete. STOPPED: The upload job has been manually stopped
    or terminated before comple"""

    status_reason: Optional[StatusReasonOrStr] = Field(default=UNSET, alias="StatusReason")
    """The reason for the current status of the upload job. Possible reasons: VALIDATION_FAILURE: The upload job has
    encountered an error or issue and was unable to complete the profile data ingestion. INTERNAL_FAILURE: Failure
    caused from service side"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the upload job was created."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletedAt")
    """The timestamp when the upload job was completed."""

    fields: Optional[dict[str, ObjectTypeField]] = Field(default=UNSET, alias="Fields")
    """The mapping between CSV Columns and Profile Object attributes for the upload job."""

    unique_key: Optional[str] = Field(default=UNSET, alias="UniqueKey")
    """The unique key columns used for de-duping the keys in the upload job."""

    results_summary: Optional[ResultsSummary] = Field(default=UNSET, alias="ResultsSummary")
    data_expiry: Optional[int] = Field(default=UNSET, alias="DataExpiry")
    """The expiry duration for the profiles ingested with the upload job."""


class GetUploadJobResponseDict(TypedDict):
    job_id: NotRequired[str]
    display_name: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceUploadJobsApiOrStr]
    status_reason: NotRequired[StatusReasonOrStr]
    created_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    fields: NotRequired[dict[str, ObjectTypeFieldDict]]
    unique_key: NotRequired[str]
    results_summary: NotRequired[ResultsSummaryDict]
    data_expiry: NotRequired[int]
