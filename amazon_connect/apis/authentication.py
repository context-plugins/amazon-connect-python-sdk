from __future__ import annotations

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
from ..errors.get_federation_token_error import GetFederationTokenErrorBody, get_federation_token_error_mapper
from ..models.get_federation_token_response import GetFederationTokenResponse
from ..server.server import Server


class Authentication:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthenticationWithRawResponse(client, server, auth)

    def get_federation_token(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFederationTokenResponse:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException; UserNotFoundException ThrottlingException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.get_federation_token(instance_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AuthenticationWithRawResponse:
        return self._with_raw_response


class AsyncAuthentication:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthenticationWithRawResponse(client, server, auth)

    async def get_federation_token(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFederationTokenResponse:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException; UserNotFoundException ThrottlingException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.get_federation_token(instance_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAuthenticationWithRawResponse:
        return self._with_raw_response


class AuthenticationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_federation_token(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFederationTokenResponse, GetFederationTokenErrorBody]:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user/federate/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFederationTokenResponse],
            error_mapper=get_federation_token_error_mapper,
            request_options=request_options,
        )


class AsyncAuthenticationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_federation_token(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFederationTokenResponse, GetFederationTokenErrorBody]:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user/federate/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFederationTokenResponse],
            error_mapper=get_federation_token_error_mapper,
            request_options=request_options,
        )
