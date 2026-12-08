from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_campaigns_access_denied_exception import ConnectCampaignsAccessDeniedException
from ..models.connect_campaigns_conflict_exception import ConnectCampaignsConflictException
from ..models.connect_campaigns_internal_server_exception import ConnectCampaignsInternalServerException
from ..models.connect_campaigns_resource_not_found_exception import ConnectCampaignsResourceNotFoundException
from ..models.connect_campaigns_validation_exception import ConnectCampaignsValidationException

UpdateCampaignCommunicationLimitsErrorBody: TypeAlias = (
    ConnectCampaignsValidationException
    | ConnectCampaignsAccessDeniedException
    | ConnectCampaignsResourceNotFoundException
    | ConnectCampaignsConflictException
    | ConnectCampaignsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateCampaignCommunicationLimitsError:
    def map(self, status_code: int, content: bytes) -> UpdateCampaignCommunicationLimitsErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectCampaignsValidationException](content)
            case 403:
                return decode_json[ConnectCampaignsAccessDeniedException](content)
            case 404:
                return decode_json[ConnectCampaignsResourceNotFoundException](content)
            case 409:
                return decode_json[ConnectCampaignsConflictException](content)
            case 500:
                return decode_json[ConnectCampaignsInternalServerException](content)
            case _:
                return RawError(status_code, content)


update_campaign_communication_limits_error_mapper: Final[
    ErrorMapper[UpdateCampaignCommunicationLimitsErrorBody]
] = _UpdateCampaignCommunicationLimitsError()
