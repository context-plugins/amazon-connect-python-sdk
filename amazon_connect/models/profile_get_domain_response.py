from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_store_response import DataStoreResponse, DataStoreResponseDict
from .domain_stats import DomainStats, DomainStatsDict
from .matching_response import MatchingResponse, MatchingResponseDict
from .rule_based_matching_response import RuleBasedMatchingResponse, RuleBasedMatchingResponseDict


class ProfileGetDomainResponse(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    default_expiration_days: Optional[int] = Field(default=UNSET, alias="DefaultExpirationDays")
    """The default number of days until the data within the domain expires."""

    default_encryption_key: Optional[str] = Field(default=UNSET, alias="DefaultEncryptionKey")
    """The default encryption key, which is an AWS managed key, is used when no specific type of encryption key is
    specified. It is used to encrypt all data before it is placed in permanent or semi-permanent storage."""

    dead_letter_queue_url: Optional[str] = Field(default=UNSET, alias="DeadLetterQueueUrl")
    """The URL of the SQS dead letter queue, which is used for reporting errors associated with ingesting data from
    third party applications."""

    stats: Optional[DomainStats] = Field(default=UNSET, alias="Stats")
    matching: Optional[MatchingResponse] = Field(default=UNSET, alias="Matching")
    rule_based_matching: Optional[RuleBasedMatchingResponse] = Field(default=UNSET, alias="RuleBasedMatching")
    data_store: Optional[DataStoreResponse] = Field(default=UNSET, alias="DataStore")
    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the domain was created."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """The timestamp of when the domain was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ProfileGetDomainResponseDict(TypedDict):
    domain_name: str
    default_expiration_days: NotRequired[int]
    default_encryption_key: NotRequired[str]
    dead_letter_queue_url: NotRequired[str]
    stats: NotRequired[DomainStatsDict]
    matching: NotRequired[MatchingResponseDict]
    rule_based_matching: NotRequired[RuleBasedMatchingResponseDict]
    data_store: NotRequired[DataStoreResponseDict]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
