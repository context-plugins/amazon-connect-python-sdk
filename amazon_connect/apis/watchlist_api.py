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
    empty_response,
    param,
    unwrap,
)
from ..errors.create_watchlist_error import CreateWatchlistErrorBody, create_watchlist_error_mapper
from ..errors.delete_watchlist_error import DeleteWatchlistErrorBody, delete_watchlist_error_mapper
from ..errors.describe_watchlist_error import DescribeWatchlistErrorBody, describe_watchlist_error_mapper
from ..errors.list_watchlists_error import ListWatchlistsErrorBody, list_watchlists_error_mapper
from ..errors.update_watchlist_error import UpdateWatchlistErrorBody, update_watchlist_error_mapper
from ..models.enums.x_amz_target_amazon_connect_service_watchlist_api import (
    XAmzTargetAmazonConnectServiceWatchlistApiOrStr,
)
from ..models.enums.x_amz_target_delete_watchlist import XAmzTargetDeleteWatchlistOrStr
from ..models.enums.x_amz_target_describe_watchlist import XAmzTargetDescribeWatchlistOrStr
from ..models.enums.x_amz_target_list_watchlists import XAmzTargetListWatchlistsOrStr
from ..models.enums.x_amz_target_update_watchlist import XAmzTargetUpdateWatchlistOrStr
from ..server.server import Server


class WatchlistApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WatchlistApiWithRawResponse(client, server, auth)

    def create_watchlist(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceWatchlistApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_watchlist(x_amz_target, request_options=request_options))

    def delete_watchlist(
        self, x_amz_target: XAmzTargetDeleteWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified watchlist from Voice ID. This API throws an exception when there are fraudsters in the
        watchlist that you are trying to delete. You must delete the fraudsters, and then delete the watchlist. Every
        domain has a default watchlist which cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_watchlist(x_amz_target, request_options=request_options))

    def describe_watchlist(
        self, x_amz_target: XAmzTargetDescribeWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified watchlist.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_watchlist(x_amz_target, request_options=request_options))

    def list_watchlists(
        self, x_amz_target: XAmzTargetListWatchlistsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all watchlists in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_watchlists(x_amz_target, request_options=request_options))

    def update_watchlist(
        self, x_amz_target: XAmzTargetUpdateWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified watchlist. Every domain has a default watchlist which cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_watchlist(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> WatchlistApiWithRawResponse:
        return self._with_raw_response


class AsyncWatchlistApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWatchlistApiWithRawResponse(client, server, auth)

    async def create_watchlist(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceWatchlistApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_watchlist(x_amz_target, request_options=request_options))

    async def delete_watchlist(
        self, x_amz_target: XAmzTargetDeleteWatchlistOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified watchlist from Voice ID. This API throws an exception when there are fraudsters in the
        watchlist that you are trying to delete. You must delete the fraudsters, and then delete the watchlist. Every
        domain has a default watchlist which cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_watchlist(x_amz_target, request_options=request_options))

    async def describe_watchlist(
        self,
        x_amz_target: XAmzTargetDescribeWatchlistOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified watchlist.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_watchlist(x_amz_target, request_options=request_options))

    async def list_watchlists(
        self, x_amz_target: XAmzTargetListWatchlistsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all watchlists in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_watchlists(x_amz_target, request_options=request_options))

    async def update_watchlist(
        self, x_amz_target: XAmzTargetUpdateWatchlistOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified watchlist. Every domain has a default watchlist which cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_watchlist(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWatchlistApiWithRawResponse:
        return self._with_raw_response


class WatchlistApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_watchlist(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceWatchlistApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWatchlistErrorBody]:
        """Creates a watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CreateWatchlist"),
            headers=[
                param[XAmzTargetAmazonConnectServiceWatchlistApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_watchlist_error_mapper,
            request_options=request_options,
        )

    def delete_watchlist(
        self, x_amz_target: XAmzTargetDeleteWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWatchlistErrorBody]:
        """Deletes the specified watchlist from Voice ID. This API throws an exception when there are fraudsters in the
        watchlist that you are trying to delete. You must delete the fraudsters, and then delete the watchlist. Every
        domain has a default watchlist which cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteWatchlist"),
            headers=[
                param[XAmzTargetDeleteWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_watchlist_error_mapper,
            request_options=request_options,
        )

    def describe_watchlist(
        self, x_amz_target: XAmzTargetDescribeWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeWatchlistErrorBody]:
        """Describes the specified watchlist.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeWatchlist"),
            headers=[
                param[XAmzTargetDescribeWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_watchlist_error_mapper,
            request_options=request_options,
        )

    def list_watchlists(
        self, x_amz_target: XAmzTargetListWatchlistsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWatchlistsErrorBody]:
        """Lists all watchlists in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListWatchlists"),
            headers=[
                param[XAmzTargetListWatchlistsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_watchlists_error_mapper,
            request_options=request_options,
        )

    def update_watchlist(
        self, x_amz_target: XAmzTargetUpdateWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWatchlistErrorBody]:
        """Updates the specified watchlist. Every domain has a default watchlist which cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#UpdateWatchlist"),
            headers=[
                param[XAmzTargetUpdateWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_watchlist_error_mapper,
            request_options=request_options,
        )


class AsyncWatchlistApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_watchlist(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceWatchlistApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWatchlistErrorBody]:
        """Creates a watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CreateWatchlist"),
            headers=[
                param[XAmzTargetAmazonConnectServiceWatchlistApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_watchlist_error_mapper,
            request_options=request_options,
        )

    async def delete_watchlist(
        self, x_amz_target: XAmzTargetDeleteWatchlistOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWatchlistErrorBody]:
        """Deletes the specified watchlist from Voice ID. This API throws an exception when there are fraudsters in the
        watchlist that you are trying to delete. You must delete the fraudsters, and then delete the watchlist. Every
        domain has a default watchlist which cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteWatchlist"),
            headers=[
                param[XAmzTargetDeleteWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_watchlist_error_mapper,
            request_options=request_options,
        )

    async def describe_watchlist(
        self,
        x_amz_target: XAmzTargetDescribeWatchlistOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeWatchlistErrorBody]:
        """Describes the specified watchlist.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeWatchlist"),
            headers=[
                param[XAmzTargetDescribeWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_watchlist_error_mapper,
            request_options=request_options,
        )

    async def list_watchlists(
        self, x_amz_target: XAmzTargetListWatchlistsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWatchlistsErrorBody]:
        """Lists all watchlists in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListWatchlists"),
            headers=[
                param[XAmzTargetListWatchlistsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_watchlists_error_mapper,
            request_options=request_options,
        )

    async def update_watchlist(
        self, x_amz_target: XAmzTargetUpdateWatchlistOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateWatchlistErrorBody]:
        """Updates the specified watchlist. Every domain has a default watchlist which cannot be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#UpdateWatchlist"),
            headers=[
                param[XAmzTargetUpdateWatchlistOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_watchlist_error_mapper,
            request_options=request_options,
        )
