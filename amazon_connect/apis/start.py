from __future__ import annotations

from typing import Any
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
    json_decoder,
    param,
    unwrap,
)
from ..errors.start_campaign1_error import StartCampaign1ErrorBody, start_campaign1_error_mapper
from ..errors.start_campaign_error import StartCampaignErrorBody, start_campaign_error_mapper
from ..errors.start_recommender_error import StartRecommenderErrorBody, start_recommender_error_mapper
from ..server.server import Server


class Start:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StartWithRawResponse(client, server, auth)

    def start_campaign(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsConflictException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_campaign(id_, request_options=request_options))

    def start_campaign1(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsConflictException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_campaign1(id_, request_options=request_options))

    def start_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts a recommender that was previously stopped. Starting a recommender resumes its ability to generate
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_recommender(domain_name, recommender_name, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StartWithRawResponse:
        return self._with_raw_response


class AsyncStart:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStartWithRawResponse(client, server, auth)

    async def start_campaign(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsConflictException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_campaign(id_, request_options=request_options))

    async def start_campaign1(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; InvalidCampaignStateException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is
                ``ConnectCampaignsValidationException | ConnectCampaignsAccessDeniedException |
                ConnectCampaignsResourceNotFoundException | ConnectCampaignsConflictException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_campaign1(id_, request_options=request_options))

    async def start_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts a recommender that was previously stopped. Starting a recommender resumes its ability to generate
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_recommender(
                domain_name, recommender_name, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStartWithRawResponse:
        return self._with_raw_response


class StartWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_campaign(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, StartCampaignErrorBody]:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/start"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=start_campaign_error_mapper,
            request_options=request_options,
        )

    def start_campaign1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, StartCampaign1ErrorBody]:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/start"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=start_campaign1_error_mapper,
            request_options=request_options,
        )

    def start_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartRecommenderErrorBody]:
        """Starts a recommender that was previously stopped. Starting a recommender resumes its ability to generate
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}/start"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_recommender_error_mapper,
            request_options=request_options,
        )


class AsyncStartWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_campaign(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, StartCampaignErrorBody]:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/start"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=start_campaign_error_mapper,
            request_options=request_options,
        )

    async def start_campaign1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, StartCampaign1ErrorBody]:
        """Starts a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/start"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=start_campaign1_error_mapper,
            request_options=request_options,
        )

    async def start_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartRecommenderErrorBody]:
        """Starts a recommender that was previously stopped. Starting a recommender resumes its ability to generate
        recommendations.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}/start"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_recommender_error_mapper,
            request_options=request_options,
        )
