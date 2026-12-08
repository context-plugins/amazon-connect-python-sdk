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
from ..errors.delete_connect_instance_config_amazon_connect_service_config_api_error import (
    DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody,
    delete_connect_instance_config_amazon_connect_service_config_api_error_mapper,
)
from ..errors.delete_connect_instance_config_error import (
    DeleteConnectInstanceConfigErrorBody,
    delete_connect_instance_config_error_mapper,
)
from ..errors.get_connect_instance_config1_error import (
    GetConnectInstanceConfig1ErrorBody,
    get_connect_instance_config1_error_mapper,
)
from ..errors.get_connect_instance_config_error import (
    GetConnectInstanceConfigErrorBody,
    get_connect_instance_config_error_mapper,
)
from ..errors.update_quick_connect_config_error import (
    UpdateQuickConnectConfigErrorBody,
    update_quick_connect_config_error_mapper,
)
from ..errors.update_user_config_error import UpdateUserConfigErrorBody, update_user_config_error_mapper
from ..models.get_connect_instance_config_response import GetConnectInstanceConfigResponse
from ..models.quick_connects_config_request import QuickConnectsConfigRequest, QuickConnectsConfigRequestDict
from ..models.users_config_request import UsersConfigRequest, UsersConfigRequestDict
from ..server.server import Server


class Config:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigWithRawResponse(client, server, auth)

    def delete_connect_instance_config(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_connect_instance_config(connect_instance_id, request_options=request_options)
        )

    def delete_connect_instance_config_amazon_connect_service_config_api(
        self,
        connect_instance_id: str,
        *,
        campaign_deletion_policy: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            campaign_deletion_policy: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_connect_instance_config_amazon_connect_service_config_api(
                connect_instance_id, campaign_deletion_policy=campaign_deletion_policy, request_options=request_options
            ),
        )

    def get_connect_instance_config(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectInstanceConfigResponse:
        """Get the specific Connect instance config.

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
            self._with_raw_response.get_connect_instance_config(connect_instance_id, request_options=request_options)
        )

    def get_connect_instance_config1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectInstanceConfigResponse:
        """Get the specific Connect instance config.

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
            self._with_raw_response.get_connect_instance_config1(connect_instance_id, request_options=request_options)
        )

    def update_quick_connect_config(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration settings for the specified quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_quick_connect_config(
                instance_id, quick_connect_id, body=body, request_options=request_options
            ),
        )

    def update_user_config(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersConfigRequest | UsersConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration settings for the specified user, including per-channel auto-accept and after
        contact work (ACW) timeout settings. This operation replaces the UpdateUserPhoneConfig API. While
        UpdateUserPhoneConfig applies the same ACW timeout to all channels, UpdateUserConfig allows you to set different
        auto-accept and ACW timeout values for each channel type.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalOperationFailedException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ConditionalOperationFailedException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_user_config(user_id, instance_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ConfigWithRawResponse:
        return self._with_raw_response


class AsyncConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigWithRawResponse(client, server, auth)

    async def delete_connect_instance_config(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connect_instance_config(
                connect_instance_id, request_options=request_options
            ),
        )

    async def delete_connect_instance_config_amazon_connect_service_config_api(
        self,
        connect_instance_id: str,
        *,
        campaign_deletion_policy: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            campaign_deletion_policy: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidStateException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                InvalidStateException | ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connect_instance_config_amazon_connect_service_config_api(
                connect_instance_id, campaign_deletion_policy=campaign_deletion_policy, request_options=request_options
            ),
        )

    async def get_connect_instance_config(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectInstanceConfigResponse:
        """Get the specific Connect instance config.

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
            await self._with_raw_response.get_connect_instance_config(
                connect_instance_id, request_options=request_options
            ),
        )

    async def get_connect_instance_config1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectInstanceConfigResponse:
        """Get the specific Connect instance config.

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
            await self._with_raw_response.get_connect_instance_config1(
                connect_instance_id, request_options=request_options
            ),
        )

    async def update_quick_connect_config(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration settings for the specified quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_quick_connect_config(
                instance_id, quick_connect_id, body=body, request_options=request_options
            ),
        )

    async def update_user_config(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersConfigRequest | UsersConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the configuration settings for the specified user, including per-channel auto-accept and after
        contact work (ACW) timeout settings. This operation replaces the UpdateUserPhoneConfig API. While
        UpdateUserPhoneConfig applies the same ACW timeout to all channels, UpdateUserConfig allows you to set different
        auto-accept and ACW timeout values for each channel type.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalOperationFailedException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ConditionalOperationFailedException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_config(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigWithRawResponse:
        return self._with_raw_response


class ConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_connect_instance_config(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConnectInstanceConfigErrorBody]:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connect_instance_config_error_mapper,
            request_options=request_options,
        )

    def delete_connect_instance_config_amazon_connect_service_config_api(
        self,
        connect_instance_id: str,
        *,
        campaign_deletion_policy: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody]:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            campaign_deletion_policy: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            query_params=[param[str | None]("campaignDeletionPolicy", campaign_deletion_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connect_instance_config_amazon_connect_service_config_api_error_mapper,
            request_options=request_options,
        )

    def get_connect_instance_config(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfigErrorBody]:
        """Get the specific Connect instance config.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectInstanceConfigResponse],
            error_mapper=get_connect_instance_config_error_mapper,
            request_options=request_options,
        )

    def get_connect_instance_config1(
        self, connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfig1ErrorBody]:
        """Get the specific Connect instance config.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectInstanceConfigResponse],
            error_mapper=get_connect_instance_config1_error_mapper,
            request_options=request_options,
        )

    def update_quick_connect_config(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQuickConnectConfigErrorBody]:
        """Updates the configuration settings for the specified quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}/config"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_quick_connect_config_error_mapper,
            request_options=request_options,
        )

    def update_user_config(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersConfigRequest | UsersConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserConfigErrorBody]:
        """Updates the configuration settings for the specified user, including per-channel auto-accept and after
        contact work (ACW) timeout settings. This operation replaces the UpdateUserPhoneConfig API. While
        UpdateUserPhoneConfig applies the same ACW timeout to all channels, UpdateUserConfig allows you to set different
        auto-accept and ACW timeout values for each channel type.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/config"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersConfigRequest | UsersConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_user_config_error_mapper,
            request_options=request_options,
        )


class AsyncConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_connect_instance_config(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConnectInstanceConfigErrorBody]:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connect_instance_config_error_mapper,
            request_options=request_options,
        )

    async def delete_connect_instance_config_amazon_connect_service_config_api(
        self,
        connect_instance_id: str,
        *,
        campaign_deletion_policy: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody]:
        """Deletes a connect instance config from the specified AWS account.

        Args:
            connect_instance_id: Value sent with the request.
            campaign_deletion_policy: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            query_params=[param[str | None]("campaignDeletionPolicy", campaign_deletion_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connect_instance_config_amazon_connect_service_config_api_error_mapper,
            request_options=request_options,
        )

    async def get_connect_instance_config(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfigErrorBody]:
        """Get the specific Connect instance config.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectInstanceConfigResponse],
            error_mapper=get_connect_instance_config_error_mapper,
            request_options=request_options,
        )

    async def get_connect_instance_config1(
        self, connect_instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfig1ErrorBody]:
        """Get the specific Connect instance config.

        Args:
            connect_instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/config"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectInstanceConfigResponse],
            error_mapper=get_connect_instance_config1_error_mapper,
            request_options=request_options,
        )

    async def update_quick_connect_config(
        self,
        instance_id: str,
        quick_connect_id: str,
        *,
        body: QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateQuickConnectConfigErrorBody]:
        """Updates the configuration settings for the specified quick connect.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            quick_connect_id: The identifier for the quick connect.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/quick-connects/{InstanceId}/{QuickConnectId}/config"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QuickConnectId", quick_connect_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_quick_connect_config_error_mapper,
            request_options=request_options,
        )

    async def update_user_config(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersConfigRequest | UsersConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserConfigErrorBody]:
        """Updates the configuration settings for the specified user, including per-channel auto-accept and after
        contact work (ACW) timeout settings. This operation replaces the UpdateUserPhoneConfig API. While
        UpdateUserPhoneConfig applies the same ACW timeout to all channels, UpdateUserConfig allows you to set different
        auto-accept and ACW timeout values for each channel type.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/config"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersConfigRequest | UsersConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_user_config_error_mapper,
            request_options=request_options,
        )
