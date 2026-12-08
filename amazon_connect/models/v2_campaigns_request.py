from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_subtype_config import ChannelSubtypeConfig, ChannelSubtypeConfigDict
from .communication_limits_config import CommunicationLimitsConfig, CommunicationLimitsConfigDict
from .communication_time_config import CommunicationTimeConfig, CommunicationTimeConfigDict
from .entry_limits_config import EntryLimitsConfig, EntryLimitsConfigDict
from .schedule import Schedule, ScheduleDict
from .source import Source, SourceDict


class V2CampaignsRequest(SdkBaseModel):
    name: str
    connect_instance_id: str = Field(alias="connectInstanceId")
    channel_subtype_config: Optional[ChannelSubtypeConfig] = Field(default=UNSET, alias="channelSubtypeConfig")
    type_: Optional[str] = Field(default=UNSET, alias="type")
    source: Optional[Source] = UNSET
    """Exactly one member is set."""

    connect_campaign_flow_arn: Optional[str] = Field(default=UNSET, alias="connectCampaignFlowArn")
    schedule: Optional[Schedule] = UNSET
    entry_limits_config: Optional[EntryLimitsConfig] = Field(default=UNSET, alias="entryLimitsConfig")
    communication_time_config: Optional[CommunicationTimeConfig] = Field(default=UNSET, alias="communicationTimeConfig")
    communication_limits_override: Optional[CommunicationLimitsConfig] = Field(
        default=UNSET, alias="communicationLimitsOverride"
    )
    tags: Optional[dict[str, str]] = UNSET


class V2CampaignsRequestDict(TypedDict):
    name: str
    connect_instance_id: str
    channel_subtype_config: NotRequired[ChannelSubtypeConfigDict]
    type_: NotRequired[str]
    source: NotRequired[SourceDict]
    connect_campaign_flow_arn: NotRequired[str]
    schedule: NotRequired[ScheduleDict]
    entry_limits_config: NotRequired[EntryLimitsConfigDict]
    communication_time_config: NotRequired[CommunicationTimeConfigDict]
    communication_limits_override: NotRequired[CommunicationLimitsConfigDict]
    tags: NotRequired[dict[str, str]]
