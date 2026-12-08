from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_campaigns_access_denied_exception import ConnectCampaignsAccessDeniedException
from ..models.connect_campaigns_internal_server_exception import ConnectCampaignsInternalServerException
from ..models.connect_campaigns_throttling_exception import ConnectCampaignsThrottlingException
from ..models.connect_campaigns_validation_exception import ConnectCampaignsValidationException

GetCampaignStateBatch1ErrorBody: TypeAlias = (
    ConnectCampaignsValidationException
    | ConnectCampaignsAccessDeniedException
    | ConnectCampaignsThrottlingException
    | ConnectCampaignsInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetCampaignStateBatch1Error:
    def map(self, status_code: int, content: bytes) -> GetCampaignStateBatch1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectCampaignsValidationException](content)
            case 403:
                return decode_json[ConnectCampaignsAccessDeniedException](content)
            case 429:
                return decode_json[ConnectCampaignsThrottlingException](content)
            case 500:
                return decode_json[ConnectCampaignsInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_campaign_state_batch1_error_mapper: Final[
    ErrorMapper[GetCampaignStateBatch1ErrorBody]
] = _GetCampaignStateBatch1Error()
