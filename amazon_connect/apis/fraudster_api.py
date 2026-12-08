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
from ..errors.associate_fraudster_error import AssociateFraudsterErrorBody, associate_fraudster_error_mapper
from ..errors.delete_fraudster_error import DeleteFraudsterErrorBody, delete_fraudster_error_mapper
from ..errors.describe_fraudster_error import DescribeFraudsterErrorBody, describe_fraudster_error_mapper
from ..errors.disassociate_fraudster_error import DisassociateFraudsterErrorBody, disassociate_fraudster_error_mapper
from ..errors.list_fraudsters_error import ListFraudstersErrorBody, list_fraudsters_error_mapper
from ..models.enums.x_amz_target_amazon_connect_service_fraudster_api import (
    XAmzTargetAmazonConnectServiceFraudsterApiOrStr,
)
from ..models.enums.x_amz_target_delete_fraudster import XAmzTargetDeleteFraudsterOrStr
from ..models.enums.x_amz_target_describe_fraudster import XAmzTargetDescribeFraudsterOrStr
from ..models.enums.x_amz_target_disassociate_fraudster import XAmzTargetDisassociateFraudsterOrStr
from ..models.enums.x_amz_target_list_fraudsters import XAmzTargetListFraudstersOrStr
from ..server.server import Server


class FraudsterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FraudsterApiWithRawResponse(client, server, auth)

    def associate_fraudster(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the fraudsters with the watchlist specified in the same domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_fraudster(x_amz_target, request_options=request_options))

    def delete_fraudster(
        self, x_amz_target: XAmzTargetDeleteFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified fraudster from Voice ID. This action disassociates the fraudster from any watchlists it
        is a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_fraudster(x_amz_target, request_options=request_options))

    def describe_fraudster(
        self, x_amz_target: XAmzTargetDescribeFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified fraudster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fraudster(x_amz_target, request_options=request_options))

    def disassociate_fraudster(
        self, x_amz_target: XAmzTargetDisassociateFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates the fraudsters from the watchlist specified. Voice ID always expects a fraudster to be a part
        of at least one watchlist. If you try to disassociate a fraudster from its only watchlist, a ValidationException
        is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_fraudster(x_amz_target, request_options=request_options))

    def list_fraudsters(
        self, x_amz_target: XAmzTargetListFraudstersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all fraudsters in a specified watchlist or domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_fraudsters(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> FraudsterApiWithRawResponse:
        return self._with_raw_response


class AsyncFraudsterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFraudsterApiWithRawResponse(client, server, auth)

    async def associate_fraudster(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the fraudsters with the watchlist specified in the same domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_fraudster(x_amz_target, request_options=request_options))

    async def delete_fraudster(
        self, x_amz_target: XAmzTargetDeleteFraudsterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified fraudster from Voice ID. This action disassociates the fraudster from any watchlists it
        is a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_fraudster(x_amz_target, request_options=request_options))

    async def describe_fraudster(
        self,
        x_amz_target: XAmzTargetDescribeFraudsterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified fraudster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_fraudster(x_amz_target, request_options=request_options))

    async def disassociate_fraudster(
        self,
        x_amz_target: XAmzTargetDisassociateFraudsterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates the fraudsters from the watchlist specified. Voice ID always expects a fraudster to be a part
        of at least one watchlist. If you try to disassociate a fraudster from its only watchlist, a ValidationException
        is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_fraudster(x_amz_target, request_options=request_options)
        )

    async def list_fraudsters(
        self, x_amz_target: XAmzTargetListFraudstersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all fraudsters in a specified watchlist or domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_fraudsters(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFraudsterApiWithRawResponse:
        return self._with_raw_response


class FraudsterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_fraudster(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateFraudsterErrorBody]:
        """Associates the fraudsters with the watchlist specified in the same domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#AssociateFraudster"),
            headers=[
                param[XAmzTargetAmazonConnectServiceFraudsterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_fraudster_error_mapper,
            request_options=request_options,
        )

    def delete_fraudster(
        self, x_amz_target: XAmzTargetDeleteFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFraudsterErrorBody]:
        """Deletes the specified fraudster from Voice ID. This action disassociates the fraudster from any watchlists it
        is a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteFraudster"),
            headers=[
                param[XAmzTargetDeleteFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_fraudster_error_mapper,
            request_options=request_options,
        )

    def describe_fraudster(
        self, x_amz_target: XAmzTargetDescribeFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFraudsterErrorBody]:
        """Describes the specified fraudster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeFraudster"),
            headers=[
                param[XAmzTargetDescribeFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fraudster_error_mapper,
            request_options=request_options,
        )

    def disassociate_fraudster(
        self, x_amz_target: XAmzTargetDisassociateFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisassociateFraudsterErrorBody]:
        """Disassociates the fraudsters from the watchlist specified. Voice ID always expects a fraudster to be a part
        of at least one watchlist. If you try to disassociate a fraudster from its only watchlist, a ValidationException
        is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DisassociateFraudster"),
            headers=[
                param[XAmzTargetDisassociateFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_fraudster_error_mapper,
            request_options=request_options,
        )

    def list_fraudsters(
        self, x_amz_target: XAmzTargetListFraudstersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFraudstersErrorBody]:
        """Lists all fraudsters in a specified watchlist or domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListFraudsters"),
            headers=[
                param[XAmzTargetListFraudstersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_fraudsters_error_mapper,
            request_options=request_options,
        )


class AsyncFraudsterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_fraudster(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceFraudsterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateFraudsterErrorBody]:
        """Associates the fraudsters with the watchlist specified in the same domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#AssociateFraudster"),
            headers=[
                param[XAmzTargetAmazonConnectServiceFraudsterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_fraudster_error_mapper,
            request_options=request_options,
        )

    async def delete_fraudster(
        self, x_amz_target: XAmzTargetDeleteFraudsterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFraudsterErrorBody]:
        """Deletes the specified fraudster from Voice ID. This action disassociates the fraudster from any watchlists it
        is a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteFraudster"),
            headers=[
                param[XAmzTargetDeleteFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_fraudster_error_mapper,
            request_options=request_options,
        )

    async def describe_fraudster(
        self,
        x_amz_target: XAmzTargetDescribeFraudsterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFraudsterErrorBody]:
        """Describes the specified fraudster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeFraudster"),
            headers=[
                param[XAmzTargetDescribeFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fraudster_error_mapper,
            request_options=request_options,
        )

    async def disassociate_fraudster(
        self,
        x_amz_target: XAmzTargetDisassociateFraudsterOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateFraudsterErrorBody]:
        """Disassociates the fraudsters from the watchlist specified. Voice ID always expects a fraudster to be a part
        of at least one watchlist. If you try to disassociate a fraudster from its only watchlist, a ValidationException
        is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DisassociateFraudster"),
            headers=[
                param[XAmzTargetDisassociateFraudsterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_fraudster_error_mapper,
            request_options=request_options,
        )

    async def list_fraudsters(
        self, x_amz_target: XAmzTargetListFraudstersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFraudstersErrorBody]:
        """Lists all fraudsters in a specified watchlist or domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListFraudsters"),
            headers=[
                param[XAmzTargetListFraudstersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_fraudsters_error_mapper,
            request_options=request_options,
        )
