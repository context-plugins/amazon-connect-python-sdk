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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_domains2_error import ListDomains2ErrorBody, list_domains2_error_mapper
from ..errors.list_domains_amazon_connect_service_domains_api_error import (
    ListDomainsAmazonConnectServiceDomainsApiErrorBody,
    list_domains_amazon_connect_service_domains_api_error_mapper,
)
from ..models.enums.x_amz_target_list_domains import XAmzTargetListDomainsOrStr
from ..models.profile_list_domains_response import ProfileListDomainsResponse
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def list_domains2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileListDomainsResponse:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domains2(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_domains_amazon_connect_service_domains_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_domains_amazon_connect_service_domains_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def list_domains2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileListDomainsResponse:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domains2(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_domains_amazon_connect_service_domains_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_domains_amazon_connect_service_domains_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_domains2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileListDomainsResponse, ListDomains2ErrorBody]:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileListDomainsResponse],
            error_mapper=list_domains2_error_mapper,
            request_options=request_options,
        )

    def list_domains_amazon_connect_service_domains_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDomainsAmazonConnectServiceDomainsApiErrorBody]:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListDomains"),
            headers=[
                param[XAmzTargetListDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_domains_amazon_connect_service_domains_api_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_domains2(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileListDomainsResponse, ListDomains2ErrorBody]:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileListDomainsResponse],
            error_mapper=list_domains2_error_mapper,
            request_options=request_options,
        )

    async def list_domains_amazon_connect_service_domains_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDomainsAmazonConnectServiceDomainsApiErrorBody]:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListDomains"),
            headers=[
                param[XAmzTargetListDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_domains_amazon_connect_service_domains_api_error_mapper,
            request_options=request_options,
        )
