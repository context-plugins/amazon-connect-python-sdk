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
from ..errors.stop_campaign1_error import StopCampaign1ErrorBody, stop_campaign1_error_mapper
from ..errors.stop_campaign_error import StopCampaignErrorBody, stop_campaign_error_mapper
from ..errors.stop_recommender_error import StopRecommenderErrorBody, stop_recommender_error_mapper
from ..errors.stop_upload_job_error import StopUploadJobErrorBody, stop_upload_job_error_mapper
from ..server.server import Server


class Stop:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StopWithRawResponse(client, server, auth)

    def stop_campaign(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Stops a campaign for the specified Amazon Connect account.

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
        return unwrap(self._with_raw_response.stop_campaign(id_, request_options=request_options))

    def stop_campaign1(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Stops a campaign for the specified Amazon Connect account.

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
        return unwrap(self._with_raw_response.stop_campaign1(id_, request_options=request_options))

    def stop_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a recommender, suspending its ability to generate recommendations. The recommender can be restarted
        later using StartRecommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_recommender(domain_name, recommender_name, request_options=request_options)
        )

    def stop_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This API stops the processing of an upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job to stop.
            job_id: The unique identifier of the upload job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_upload_job(domain_name, job_id, request_options=request_options))

    @property
    def with_raw_response(self) -> StopWithRawResponse:
        return self._with_raw_response


class AsyncStop:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStopWithRawResponse(client, server, auth)

    async def stop_campaign(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Stops a campaign for the specified Amazon Connect account.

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
        return unwrap(await self._with_raw_response.stop_campaign(id_, request_options=request_options))

    async def stop_campaign1(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Stops a campaign for the specified Amazon Connect account.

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
        return unwrap(await self._with_raw_response.stop_campaign1(id_, request_options=request_options))

    async def stop_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a recommender, suspending its ability to generate recommendations. The recommender can be restarted
        later using StartRecommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_recommender(
                domain_name, recommender_name, request_options=request_options
            ),
        )

    async def stop_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This API stops the processing of an upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job to stop.
            job_id: The unique identifier of the upload job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_upload_job(domain_name, job_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStopWithRawResponse:
        return self._with_raw_response


class StopWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def stop_campaign(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, StopCampaignErrorBody]:
        """Stops a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=stop_campaign_error_mapper,
            request_options=request_options,
        )

    def stop_campaign1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, StopCampaign1ErrorBody]:
        """Stops a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=stop_campaign1_error_mapper,
            request_options=request_options,
        )

    def stop_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopRecommenderErrorBody]:
        """Stops a recommender, suspending its ability to generate recommendations. The recommender can be restarted
        later using StartRecommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}/stop"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_recommender_error_mapper,
            request_options=request_options,
        )

    def stop_upload_job(
        self, domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopUploadJobErrorBody]:
        """This API stops the processing of an upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job to stop.
            job_id: The unique identifier of the upload job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}/stop"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_upload_job_error_mapper,
            request_options=request_options,
        )


class AsyncStopWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def stop_campaign(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, StopCampaignErrorBody]:
        """Stops a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=stop_campaign_error_mapper,
            request_options=request_options,
        )

    async def stop_campaign1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, StopCampaign1ErrorBody]:
        """Stops a campaign for the specified Amazon Connect account.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api("/v2/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=stop_campaign1_error_mapper,
            request_options=request_options,
        )

    async def stop_recommender(
        self, domain_name: str, recommender_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopRecommenderErrorBody]:
        """Stops a recommender, suspending its ability to generate recommendations. The recommender can be restarted
        later using StartRecommender.

        Args:
            domain_name: The unique name of the domain.
            recommender_name: The name of the recommender to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/recommenders/{RecommenderName}/stop"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RecommenderName", recommender_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_recommender_error_mapper,
            request_options=request_options,
        )

    async def stop_upload_job(
        self, domain_name: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopUploadJobErrorBody]:
        """This API stops the processing of an upload job.

        Args:
            domain_name: The unique name of the domain containing the upload job to stop.
            job_id: The unique identifier of the upload job to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/upload-jobs/{JobId}/stop"),
            path_params=[param[str]("DomainName", domain_name), param[str]("JobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_upload_job_error_mapper,
            request_options=request_options,
        )
