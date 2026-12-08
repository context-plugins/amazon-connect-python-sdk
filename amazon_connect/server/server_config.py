from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://connect.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonConnectServiceApplicationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://app-integrations.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonConnectServiceApplicationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://profile.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonConnectServiceCampaignsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://connect-campaigns.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonConnectServiceCampaignsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonConnectServiceCaseRulesApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://cases.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonConnectServiceCaseRulesApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class TertiaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://voiceid.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class TertiaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class TertiaryAmazonConnectServiceOperationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://contact-lens.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class TertiaryAmazonConnectServiceOperationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAmazonConnectServiceParticipantApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://participant.connect.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAmazonConnectServiceParticipantApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_amazon_connect_service_applications_api: DefaultAmazonConnectServiceApplicationsApiConfig = Field(
        default_factory=DefaultAmazonConnectServiceApplicationsApiConfig
    )
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)
    default_amazon_connect_service_campaigns_api: DefaultAmazonConnectServiceCampaignsApiConfig = Field(
        default_factory=DefaultAmazonConnectServiceCampaignsApiConfig
    )
    default_amazon_connect_service_case_rules_api: DefaultAmazonConnectServiceCaseRulesApiConfig = Field(
        default_factory=DefaultAmazonConnectServiceCaseRulesApiConfig
    )
    tertiary: TertiaryConfig = Field(default_factory=TertiaryConfig)
    tertiary_amazon_connect_service_operations_api: TertiaryAmazonConnectServiceOperationsApiConfig = Field(
        default_factory=TertiaryAmazonConnectServiceOperationsApiConfig
    )
    default_amazon_connect_service_participant_api: DefaultAmazonConnectServiceParticipantApiConfig = Field(
        default_factory=DefaultAmazonConnectServiceParticipantApiConfig
    )

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_amazon_connect_service_applications_api: NotRequired[DefaultAmazonConnectServiceApplicationsApiConfigDict]
    secondary: NotRequired[SecondaryConfigDict]
    default_amazon_connect_service_campaigns_api: NotRequired[DefaultAmazonConnectServiceCampaignsApiConfigDict]
    default_amazon_connect_service_case_rules_api: NotRequired[DefaultAmazonConnectServiceCaseRulesApiConfigDict]
    tertiary: NotRequired[TertiaryConfigDict]
    tertiary_amazon_connect_service_operations_api: NotRequired[TertiaryAmazonConnectServiceOperationsApiConfigDict]
    default_amazon_connect_service_participant_api: NotRequired[DefaultAmazonConnectServiceParticipantApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
