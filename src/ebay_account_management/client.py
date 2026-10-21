# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Main facade for the Account Management SDK."""

from __future__ import annotations

from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.graphql.dynamic_graphql_client import DynamicGraphQLClient
from .clients.graphql.e_bay_graphql_client import EBayGraphQLClient
from .clients.rest.account_v1_client import AccountV1Client
from .clients.rest.account_v2_client import AccountV2Client
from .clients.rest.finances_client import FinancesClient
from .configuration.account_management_configuration import (
    AccountManagementConfiguration,
)
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .generated_kiota.account_v1.account_v1_api_client import AccountV1ApiClient
from .generated_kiota.account_v2.account_v2_api_client import AccountV2ApiClient
from .generated_kiota.finances.finances_api_client import FinancesApiClient

T = TypeVar("T", AccountV1ApiClient, AccountV2ApiClient, FinancesApiClient)


class AccountManagementClient:
    def __init__(self, config: AccountManagementConfiguration | None = None) -> None:
        if config is None:
            config = AccountManagementConfiguration()
        self.configuration = config

        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.account_v1 = AccountV1Client(
            self._create_kiota_client(AccountV1ApiClient, auth, config.get_account_v1_base_url()), config
        )
        self.account_v2 = AccountV2Client(
            self._create_kiota_client(AccountV2ApiClient, auth, config.get_account_v2_base_url()), config
        )
        self.finances = FinancesClient(
            self._create_kiota_client(FinancesApiClient, auth, config.get_finances_base_url()), config
        )
        dynamic = DynamicGraphQLClient(config)
        self._graphql_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )
        self.graphql: EBayGraphQLClient = EBayGraphQLClient(
            dynamic,
            config,
            http_client=self._graphql_http_client,
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()
        await self._graphql_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

