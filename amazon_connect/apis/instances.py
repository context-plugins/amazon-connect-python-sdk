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
from ..errors.create_instance_error import CreateInstanceErrorBody, create_instance_error_mapper
from ..errors.delete_instance_error import DeleteInstanceErrorBody, delete_instance_error_mapper
from ..errors.describe_instance_error import DescribeInstanceErrorBody, describe_instance_error_mapper
from ..errors.list_instances_error import ListInstancesErrorBody, list_instances_error_mapper
from ..models.create_instance_response import CreateInstanceResponse
from ..models.describe_instance_response import DescribeInstanceResponse
from ..models.instance_request import InstanceRequest, InstanceRequestDict
from ..models.list_instances_response import ListInstancesResponse
from ..server.server import Server


class Instances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstancesWithRawResponse(client, server, auth)

    def create_instance(
        self,
        *,
        body: InstanceRequest | InstanceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInstanceResponse:
        """This API is in preview release for Connect Customer and is subject to change. Initiates an Connect Customer
        instance with all the supported channels enabled. It does not attach any storage, such as Amazon Simple Storage
        Service (Amazon S3) or Amazon Kinesis. It also does not allow for any configurations on features, such as
        Contact Lens for Connect Customer. For more information, see Create an Connect Customer instance in the Connect
        Customer Administrator Guide. Connect Customer enforces a limit on the total number of instances that you can
        create or delete in 30 days. If you exceed this limit, you will get an error message indicating there has been
        an excessive number of attempts at creating or deleting instances. You must wait 30 days before you can restart
        creating and deleting instances in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_instance(body=body, request_options=request_options))

    def delete_instance(
        self, instance_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Deletes the Connect Customer
        instance. For more information, see Delete your Connect Customer instance in the Connect Customer Administrator
        Guide. Connect Customer enforces a limit on the total number of instances that you can create or delete in 30
        days. If you exceed this limit, you will get an error message indicating there has been an excessive number of
        attempts at creating or deleting instances. You must wait 30 days before you can restart creating and deleting
        instances in your account.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_instance(
                instance_id, client_token=client_token, request_options=request_options
            ),
        )

    def describe_instance(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeInstanceResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns the current state of
        the specified instance identifier. It tracks the instance while it is being created and returns an error status,
        if applicable. If an instance is not created successfully, the instance status reason field returns details
        relevant to the reason. The instance in a failed state is returned only for 24 hours after the CreateInstance
        API was invoked.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.describe_instance(instance_id, request_options=request_options))

    def list_instances(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstancesResponse:
        """This API is in preview release for Connect Customer and is subject to change. Return a list of instances
        which are in active state, creation-in-progress state, and failed state. Instances that aren't successfully
        created (they are in a failed state) are returned only for 24 hours after the CreateInstance API was invoked.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ``error`` is ``InvalidRequestException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_instances(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InstancesWithRawResponse:
        return self._with_raw_response


class AsyncInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstancesWithRawResponse(client, server, auth)

    async def create_instance(
        self,
        *,
        body: InstanceRequest | InstanceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInstanceResponse:
        """This API is in preview release for Connect Customer and is subject to change. Initiates an Connect Customer
        instance with all the supported channels enabled. It does not attach any storage, such as Amazon Simple Storage
        Service (Amazon S3) or Amazon Kinesis. It also does not allow for any configurations on features, such as
        Contact Lens for Connect Customer. For more information, see Create an Connect Customer instance in the Connect
        Customer Administrator Guide. Connect Customer enforces a limit on the total number of instances that you can
        create or delete in 30 days. If you exceed this limit, you will get an error message indicating there has been
        an excessive number of attempts at creating or deleting instances. You must wait 30 days before you can restart
        creating and deleting instances in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.create_instance(body=body, request_options=request_options))

    async def delete_instance(
        self,
        instance_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """This API is in preview release for Connect Customer and is subject to change. Deletes the Connect Customer
        instance. For more information, see Delete your Connect Customer instance in the Connect Customer Administrator
        Guide. Connect Customer enforces a limit on the total number of instances that you can create or delete in 30
        days. If you exceed this limit, you will get an error message indicating there has been an excessive number of
        attempts at creating or deleting instances. You must wait 30 days before you can restart creating and deleting
        instances in your account.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_instance(
                instance_id, client_token=client_token, request_options=request_options
            ),
        )

    async def describe_instance(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeInstanceResponse:
        """This API is in preview release for Connect Customer and is subject to change. Returns the current state of
        the specified instance identifier. It tracks the instance while it is being created and returns an error status,
        if applicable. If an instance is not created successfully, the instance status reason field returns details
        relevant to the reason. The instance in a failed state is returned only for 24 hours after the CreateInstance
        API was invoked.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.describe_instance(instance_id, request_options=request_options))

    async def list_instances(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstancesResponse:
        """This API is in preview release for Connect Customer and is subject to change. Return a list of instances
        which are in active state, creation-in-progress state, and failed state. Instances that aren't successfully
        created (they are in a failed state) are returned only for 24 hours after the CreateInstance API was invoked.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ``error`` is ``InvalidRequestException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_instances(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInstancesWithRawResponse:
        return self._with_raw_response


class InstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_instance(
        self,
        *,
        body: InstanceRequest | InstanceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInstanceResponse, CreateInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Initiates an Connect Customer
        instance with all the supported channels enabled. It does not attach any storage, such as Amazon Simple Storage
        Service (Amazon S3) or Amazon Kinesis. It also does not allow for any configurations on features, such as
        Contact Lens for Connect Customer. For more information, see Create an Connect Customer instance in the Connect
        Customer Administrator Guide. Connect Customer enforces a limit on the total number of instances that you can
        create or delete in 30 days. If you exceed this limit, you will get an error message indicating there has been
        an excessive number of attempts at creating or deleting instances. You must wait 30 days before you can restart
        creating and deleting instances in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceRequest | InstanceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInstanceResponse],
            error_mapper=create_instance_error_mapper,
            request_options=request_options,
        )

    def delete_instance(
        self, instance_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Deletes the Connect Customer
        instance. For more information, see Delete your Connect Customer instance in the Connect Customer Administrator
        Guide. Connect Customer enforces a limit on the total number of instances that you can create or delete in 30
        days. If you exceed this limit, you will get an error message indicating there has been an excessive number of
        attempts at creating or deleting instances. You must wait 30 days before you can restart creating and deleting
        instances in your account.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    def describe_instance(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeInstanceResponse, DescribeInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns the current state of
        the specified instance identifier. It tracks the instance while it is being created and returns an error status,
        if applicable. If an instance is not created successfully, the instance status reason field returns details
        relevant to the reason. The instance in a failed state is returned only for 24 hours after the CreateInstance
        API was invoked.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInstanceResponse],
            error_mapper=describe_instance_error_mapper,
            request_options=request_options,
        )

    def list_instances(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstancesResponse, ListInstancesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Return a list of instances
        which are in active state, creation-in-progress state, and failed state. Instances that aren't successfully
        created (they are in a failed state) are returned only for 24 hours after the CreateInstance API was invoked.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstancesResponse],
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )


class AsyncInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_instance(
        self,
        *,
        body: InstanceRequest | InstanceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInstanceResponse, CreateInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Initiates an Connect Customer
        instance with all the supported channels enabled. It does not attach any storage, such as Amazon Simple Storage
        Service (Amazon S3) or Amazon Kinesis. It also does not allow for any configurations on features, such as
        Contact Lens for Connect Customer. For more information, see Create an Connect Customer instance in the Connect
        Customer Administrator Guide. Connect Customer enforces a limit on the total number of instances that you can
        create or delete in 30 days. If you exceed this limit, you will get an error message indicating there has been
        an excessive number of attempts at creating or deleting instances. You must wait 30 days before you can restart
        creating and deleting instances in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceRequest | InstanceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInstanceResponse],
            error_mapper=create_instance_error_mapper,
            request_options=request_options,
        )

    async def delete_instance(
        self,
        instance_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Deletes the Connect Customer
        instance. For more information, see Delete your Connect Customer instance in the Connect Customer Administrator
        Guide. Connect Customer enforces a limit on the total number of instances that you can create or delete in 30
        days. If you exceed this limit, you will get an error message indicating there has been an excessive number of
        attempts at creating or deleting instances. You must wait 30 days before you can restart creating and deleting
        instances in your account.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                If not provided, the Amazon Web Services SDK populates this field. For more information about
                idempotency, see Making retries safe with idempotent APIs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    async def describe_instance(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeInstanceResponse, DescribeInstanceErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Returns the current state of
        the specified instance identifier. It tracks the instance while it is being created and returns an error status,
        if applicable. If an instance is not created successfully, the instance status reason field returns details
        relevant to the reason. The instance in a failed state is returned only for 24 hours after the CreateInstance
        API was invoked.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInstanceResponse],
            error_mapper=describe_instance_error_mapper,
            request_options=request_options,
        )

    async def list_instances(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstancesResponse, ListInstancesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Return a list of instances
        which are in active state, creation-in-progress state, and failed state. Instances that aren't successfully
        created (they are in a failed state) are returned only for 24 hours after the CreateInstance API was invoked.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstancesResponse],
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )
