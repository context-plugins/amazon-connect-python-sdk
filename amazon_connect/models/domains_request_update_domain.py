from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_store_request import DataStoreRequest, DataStoreRequestDict
from .matching_request import MatchingRequest, MatchingRequestDict
from .rule_based_matching_request import RuleBasedMatchingRequest, RuleBasedMatchingRequestDict


class DomainsRequestUpdateDomain(SdkBaseModel):
    default_expiration_days: Optional[int] = Field(default=UNSET, alias="DefaultExpirationDays")
    """The default number of days until the data within the domain expires."""

    default_encryption_key: Optional[str] = Field(default=UNSET, alias="DefaultEncryptionKey")
    """The default encryption key, which is an AWS managed key, is used when no specific type of encryption key is
    specified. It is used to encrypt all data before it is placed in permanent or semi-permanent storage. If specified
    as an empty string, it will clear any existing value."""

    dead_letter_queue_url: Optional[str] = Field(default=UNSET, alias="DeadLetterQueueUrl")
    """The URL of the SQS dead letter queue, which is used for reporting errors associated with ingesting data from
    third party applications. If specified as an empty string, it will clear any existing value. You must set up a
    policy on the DeadLetterQueue for the SendMessage operation to enable Amazon Connect Customer Profiles to send
    messages to the DeadLetterQueue."""

    matching: Optional[MatchingRequest] = Field(default=UNSET, alias="Matching")
    rule_based_matching: Optional[RuleBasedMatchingRequest] = Field(default=UNSET, alias="RuleBasedMatching")
    data_store: Optional[DataStoreRequest] = Field(default=UNSET, alias="DataStore")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsRequestUpdateDomainDict(TypedDict):
    default_expiration_days: NotRequired[int]
    default_encryption_key: NotRequired[str]
    dead_letter_queue_url: NotRequired[str]
    matching: NotRequired[MatchingRequestDict]
    rule_based_matching: NotRequired[RuleBasedMatchingRequestDict]
    data_store: NotRequired[DataStoreRequestDict]
    tags: NotRequired[dict[str, str]]
