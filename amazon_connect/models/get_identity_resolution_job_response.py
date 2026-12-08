from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_merging import AutoMerging, AutoMergingDict
from .enums.status_amazon_connect_service_identity_resolution_jobs_api import (
    StatusAmazonConnectServiceIdentityResolutionJobsApiOrStr,
)
from .exporting_location import ExportingLocation, ExportingLocationDict
from .job_stats import JobStats, JobStatsDict


class GetIdentityResolutionJobResponse(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The unique name of the domain."""

    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The unique identifier of the Identity Resolution Job."""

    status: Optional[StatusAmazonConnectServiceIdentityResolutionJobsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Identity Resolution Job. PENDING: The Identity Resolution Job is scheduled but has not started
    yet. If you turn off the Identity Resolution feature in your domain, jobs in the PENDING state are deleted.
    PREPROCESSING: The Identity Resolution Job is loading your data. FIND_MATCHING: The Identity Resolution Job is using
    the machine learning model to identify profiles that belong to the same matching group. MERGING: The Identity
    Resolution Job is merging duplicate profiles. COMPLETED: The Identity Resolution Job completed successfully.
    PARTIAL_SUCCESS: There's a system error and"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error messages that are generated when the Identity Resolution Job runs."""

    job_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="JobStartTime")
    """The timestamp of when the Identity Resolution Job was started or will be started."""

    job_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="JobEndTime")
    """The timestamp of when the Identity Resolution Job was completed."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the Identity Resolution Job was most recently edited."""

    job_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="JobExpirationTime")
    """The timestamp of when the Identity Resolution Job will expire."""

    auto_merging: Optional[AutoMerging] = Field(default=UNSET, alias="AutoMerging")
    exporting_location: Optional[ExportingLocation] = Field(default=UNSET, alias="ExportingLocation")
    job_stats: Optional[JobStats] = Field(default=UNSET, alias="JobStats")


class GetIdentityResolutionJobResponseDict(TypedDict):
    domain_name: NotRequired[str]
    job_id: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceIdentityResolutionJobsApiOrStr]
    message: NotRequired[str]
    job_start_time: NotRequired[RFC3339DateTime]
    job_end_time: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    job_expiration_time: NotRequired[RFC3339DateTime]
    auto_merging: NotRequired[AutoMergingDict]
    exporting_location: NotRequired[ExportingLocationDict]
    job_stats: NotRequired[JobStatsDict]
