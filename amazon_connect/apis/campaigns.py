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
from ..errors.create_campaign1_error import CreateCampaign1ErrorBody, create_campaign1_error_mapper
from ..errors.create_campaign_error import CreateCampaignErrorBody, create_campaign_error_mapper
from ..errors.delete_campaign1_error import DeleteCampaign1ErrorBody, delete_campaign1_error_mapper
from ..errors.delete_campaign_error import DeleteCampaignErrorBody, delete_campaign_error_mapper
from ..errors.describe_campaign1_error import DescribeCampaign1ErrorBody, describe_campaign1_error_mapper
from ..errors.describe_campaign_error import DescribeCampaignErrorBody, describe_campaign_error_mapper
from ..models.campaigns_request import CampaignsRequest, CampaignsRequestDict
from ..models.connect_campaigns_describe_campaign_response import ConnectCampaignsDescribeCampaignResponse
from ..models.create_campaign_response import CreateCampaignResponse
from ..models.describe_campaign_response import DescribeCampaignResponse
from ..models.v2_campaigns_request import V2CampaignsRequest, V2CampaignsRequestDict
from ..server.server import Server


class Campaigns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CampaignsWithRawResponse(client, server, auth)

    def create_campaign(
        self,
        *,
        body: CampaignsRequest | CampaignsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCampaignResponse:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsServiceQuotaExceededException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_campaign(body=body, request_options=request_options))

    def create_campaign1(
        self,
        *,
        body: V2CampaignsRequest | V2CampaignsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCampaignResponse:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsServiceQuotaExceededException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_campaign1(body=body, request_options=request_options))

    def delete_campaign(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_campaign(id_, request_options=request_options))

    def delete_campaign1(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_campaign1(id_, request_options=request_options))

    def describe_campaign(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeCampaignResponse:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_campaign(id_, request_options=request_options))

    def describe_campaign1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ConnectCampaignsDescribeCampaignResponse:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_campaign1(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> CampaignsWithRawResponse:
        return self._with_raw_response


class AsyncCampaigns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCampaignsWithRawResponse(client, server, auth)

    async def create_campaign(
        self,
        *,
        body: CampaignsRequest | CampaignsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCampaignResponse:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsServiceQuotaExceededException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_campaign(body=body, request_options=request_options))

    async def create_campaign1(
        self,
        *,
        body: V2CampaignsRequest | V2CampaignsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCampaignResponse:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsServiceQuotaExceededException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_campaign1(body=body, request_options=request_options))

    async def delete_campaign(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_campaign(id_, request_options=request_options))

    async def delete_campaign1(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_campaign1(id_, request_options=request_options))

    async def describe_campaign(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeCampaignResponse:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_campaign(id_, request_options=request_options))

    async def describe_campaign1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ConnectCampaignsDescribeCampaignResponse:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_campaign1(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCampaignsWithRawResponse:
        return self._with_raw_response


class CampaignsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_campaign(
        self,
        *,
        body: CampaignsRequest | CampaignsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCampaignResponse, CreateCampaignErrorBody]:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsRequest | CampaignsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCampaignResponse],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    def create_campaign1(
        self,
        *,
        body: V2CampaignsRequest | V2CampaignsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCampaignResponse, CreateCampaign1ErrorBody]:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsRequest | V2CampaignsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCampaignResponse],
            error_mapper=create_campaign1_error_mapper,
            request_options=request_options,
        )

    def delete_campaign(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaignErrorBody]:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    def delete_campaign1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaign1ErrorBody]:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_campaign1_error_mapper,
            request_options=request_options,
        )

    def describe_campaign(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCampaignResponse, DescribeCampaignErrorBody]:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCampaignResponse],
            error_mapper=describe_campaign_error_mapper,
            request_options=request_options,
        )

    def describe_campaign1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectCampaignsDescribeCampaignResponse, DescribeCampaign1ErrorBody]:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ConnectCampaignsDescribeCampaignResponse],
            error_mapper=describe_campaign1_error_mapper,
            request_options=request_options,
        )


class AsyncCampaignsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_campaign(
        self,
        *,
        body: CampaignsRequest | CampaignsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCampaignResponse, CreateCampaignErrorBody]:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsRequest | CampaignsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCampaignResponse],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    async def create_campaign1(
        self,
        *,
        body: V2CampaignsRequest | V2CampaignsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCampaignResponse, CreateCampaign1ErrorBody]:
        """Creates a campaign for the specified Amazon Connect account. This API is idempotent.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2CampaignsRequest | V2CampaignsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCampaignResponse],
            error_mapper=create_campaign1_error_mapper,
            request_options=request_options,
        )

    async def delete_campaign(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaignErrorBody]:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_campaign_error_mapper,
            request_options=request_options,
        )

    async def delete_campaign1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCampaign1ErrorBody]:
        """Deletes a campaign from the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_campaign1_error_mapper,
            request_options=request_options,
        )

    async def describe_campaign(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCampaignResponse, DescribeCampaignErrorBody]:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCampaignResponse],
            error_mapper=describe_campaign_error_mapper,
            request_options=request_options,
        )

    async def describe_campaign1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectCampaignsDescribeCampaignResponse, DescribeCampaign1ErrorBody]:
        """Describes the specific campaign.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ConnectCampaignsDescribeCampaignResponse],
            error_mapper=describe_campaign1_error_mapper,
            request_options=request_options,
        )
