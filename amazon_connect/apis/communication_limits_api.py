from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_campaign_communication_limits_error import (
    DeleteCampaignCommunicationLimitsErrorBody,
    delete_campaign_communication_limits_error_mapper,
)
from ..errors.get_instance_communication_limits_error import (
    GetInstanceCommunicationLimitsErrorBody,
    get_instance_communication_limits_error_mapper,
)
from ..errors.put_instance_communication_limits_error import (
    PutInstanceCommunicationLimitsErrorBody,
    put_instance_communication_limits_error_mapper,
)
from ..errors.update_campaign_communication_limits_error import (
    UpdateCampaignCommunicationLimitsErrorBody,
    update_campaign_communication_limits_error_mapper,
)
from ..models.get_instance_communication_limits_response import GetInstanceCommunicationLimitsResponse
from ..models.v2_campaigns_communication_limits_request import (
    V2CampaignsCommunicationLimitsRequest,
    V2CampaignsCommunicationLimitsRequestDict,
)
from ..models.v2_connect_instance_communication_limits_request import (
    V2ConnectInstanceCommunicationLimitsRequest,
    V2ConnectInstanceCommunicationLimitsRequestDict,
)
from ..server.server import Server


class CommunicationLimitsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommunicationLimitsApiWithRawResponse(client, server, auth)

    def delete_campaign_communication_limits(
        self, id_: str, config: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            config: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_campaign_communication_limits(id_, config, request_options=request_options)
        )

    def get_instance_communication_limits(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInstanceCommunicationLimitsResponse:
        """Get the instance communication limits.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_instance_communication_limits(
                connect_instance_id, request_options=request_options
            ),
        )

    def put_instance_communication_limits(
        self,
        connect_instance_id: str,
        *,
        body: (
            V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Put the instance communication limits. This API is idempotent.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_instance_communication_limits(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    def update_campaign_communication_limits(
        self,
        id_: str,
        *,
        body: V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_campaign_communication_limits(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CommunicationLimitsApiWithRawResponse:
        return self._with_raw_response


class AsyncCommunicationLimitsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommunicationLimitsApiWithRawResponse(client, server, auth)

    async def delete_campaign_communication_limits(
        self, id_: str, config: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            config: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_campaign_communication_limits(
                id_, config, request_options=request_options
            ),
        )

    async def get_instance_communication_limits(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInstanceCommunicationLimitsResponse:
        """Get the instance communication limits.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_instance_communication_limits(
                connect_instance_id, request_options=request_options
            ),
        )

    async def put_instance_communication_limits(
        self,
        connect_instance_id: str,
        *,
        body: (
            V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Put the instance communication limits. This API is idempotent.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_instance_communication_limits(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    async def update_campaign_communication_limits(
        self,
        id_: str,
        *,
        body: V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_campaign_communication_limits(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCommunicationLimitsApiWithRawResponse:
        return self._with_raw_response


class CommunicationLimitsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_campaign_communication_limits(
        self, id_: str, config: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaignCommunicationLimitsErrorBody]:
        """Deletes the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            config: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/campaigns/{id}/communication-limits"
            ),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("config", config)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_campaign_communication_limits_error_mapper,
            request_options=request_options,
        )

    def get_instance_communication_limits(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceCommunicationLimitsResponse, GetInstanceCommunicationLimitsErrorBody]:
        """Get the instance communication limits.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/communication-limits"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInstanceCommunicationLimitsResponse],
            error_mapper=get_instance_communication_limits_error_mapper,
            request_options=request_options,
        )

    def put_instance_communication_limits(
        self,
        connect_instance_id: str,
        *,
        body: (
            V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutInstanceCommunicationLimitsErrorBody]:
        """Put the instance communication limits. This API is idempotent.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/communication-limits"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=put_instance_communication_limits_error_mapper,
            request_options=request_options,
        )

    def update_campaign_communication_limits(
        self,
        id_: str,
        *,
        body: V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignCommunicationLimitsErrorBody]:
        """Updates the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/campaigns/{id}/communication-limits"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_campaign_communication_limits_error_mapper,
            request_options=request_options,
        )


class AsyncCommunicationLimitsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_campaign_communication_limits(
        self, id_: str, config: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaignCommunicationLimitsErrorBody]:
        """Deletes the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            config: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/campaigns/{id}/communication-limits"
            ),
            path_params=[param[str]("id", id_)],
            query_params=[param[str]("config", config)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_campaign_communication_limits_error_mapper,
            request_options=request_options,
        )

    async def get_instance_communication_limits(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInstanceCommunicationLimitsResponse, GetInstanceCommunicationLimitsErrorBody]:
        """Get the instance communication limits.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/communication-limits"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInstanceCommunicationLimitsResponse],
            error_mapper=get_instance_communication_limits_error_mapper,
            request_options=request_options,
        )

    async def put_instance_communication_limits(
        self,
        connect_instance_id: str,
        *,
        body: (
            V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutInstanceCommunicationLimitsErrorBody]:
        """Put the instance communication limits. This API is idempotent.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/communication-limits"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=put_instance_communication_limits_error_mapper,
            request_options=request_options,
        )

    async def update_campaign_communication_limits(
        self,
        id_: str,
        *,
        body: V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCampaignCommunicationLimitsErrorBody]:
        """Updates the communication limits config for a campaign. This API is idempotent.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/campaigns/{id}/communication-limits"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_campaign_communication_limits_error_mapper,
            request_options=request_options,
        )
