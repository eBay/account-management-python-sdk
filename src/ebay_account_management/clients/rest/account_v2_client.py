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
"""Typed Account V2 REST wrapper.

One method per operationId, delegating to the generated Kiota
`AccountV2ApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.account_management_configuration import (
    AccountManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.account_v2.account_v2_api_client import AccountV2ApiClient
from ...generated_kiota.account_v2.user_preferences.user_preferences_request_builder import (
    User_preferencesRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.account_v2.models.create_calculated_shipping_rules_request import (
        CreateCalculatedShippingRulesRequest,
    )
    from ...generated_kiota.account_v2.models.create_flat_shipping_rules_request import (
        CreateFlatShippingRulesRequest,
    )
    from ...generated_kiota.account_v2.models.create_promotional_shipping_rule_request import (
        CreatePromotionalShippingRuleRequest,
    )
    from ...generated_kiota.account_v2.models.get_combined_shipping_rules_public_api_response import (
        GetCombinedShippingRulesPublicApiResponse,
    )
    from ...generated_kiota.account_v2.models.get_user_preferences_response import (
        GetUserPreferencesResponse,
    )
    from ...generated_kiota.account_v2.models.payout_settings_response import (
        PayoutSettingsResponse,
    )
    from ...generated_kiota.account_v2.models.rate_table_details import RateTableDetails
    from ...generated_kiota.account_v2.models.rate_table_update import RateTableUpdate
    from ...generated_kiota.account_v2.models.set_user_preferences_request import (
        SetUserPreferencesRequest,
    )
    from ...generated_kiota.account_v2.models.update_calculated_shipping_rules_request import (
        UpdateCalculatedShippingRulesRequest,
    )
    from ...generated_kiota.account_v2.models.update_combined_payments_request import (
        UpdateCombinedPaymentsRequest,
    )
    from ...generated_kiota.account_v2.models.update_flat_shipping_rules_request import (
        UpdateFlatShippingRulesRequest,
    )
    from ...generated_kiota.account_v2.models.update_payout_percentage_request import (
        UpdatePayoutPercentageRequest,
    )
    from ...generated_kiota.account_v2.models.update_promotional_shipping_rule_request import (
        UpdatePromotionalShippingRuleRequest,
    )

class AccountV2Client(KiotaRestClient):
    def __init__(self, kiota: AccountV2ApiClient, config: AccountManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_rate_table(
        self,
        rate_table_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["RateTableDetails"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.rate_table.by_rate_table_id(rate_table_id).get(request_configuration=config),
        )

    async def update_shipping_cost(
        self,
        rate_table_id: str,
        body: "RateTableUpdate",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.rate_table.by_rate_table_id(rate_table_id).update_shipping_cost.post(body, request_configuration=config),
        )
        return None

    async def get_payout_settings(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PayoutSettingsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payout_settings.get(request_configuration=config),
        )

    async def update_payout_percentage(
        self,
        body: "UpdatePayoutPercentageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.payout_settings.update_percentage.post(body, request_configuration=config),
        )
        return None

    async def create_calculated_shipping_rules(
        self,
        body: "CreateCalculatedShippingRulesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.create_calculated_shipping_rules.post(body, request_configuration=config),
        )
        return None

    async def create_flat_shipping_rules(
        self,
        body: "CreateFlatShippingRulesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.create_flat_shipping_rules.post(body, request_configuration=config),
        )
        return None

    async def create_promotional_shipping_rule(
        self,
        body: "CreatePromotionalShippingRuleRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.create_promotional_shipping_rule.post(body, request_configuration=config),
        )
        return None

    async def get_combined_shipping_rules(
        self,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetCombinedShippingRulesPublicApiResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.get(request_configuration=config),
        )

    async def update_calculated_shipping_rules(
        self,
        body: "UpdateCalculatedShippingRulesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.update_calculated_shipping_rules.post(body, request_configuration=config),
        )
        return None

    async def update_combined_payments(
        self,
        body: "UpdateCombinedPaymentsRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.update_combined_payments.post(body, request_configuration=config),
        )
        return None

    async def update_flat_shipping_rules(
        self,
        body: "UpdateFlatShippingRulesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.update_flat_shipping_rules.post(body, request_configuration=config),
        )
        return None

    async def update_promotional_shipping_rule(
        self,
        body: "UpdatePromotionalShippingRuleRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.combined_shipping_rules.update_promotional_shipping_rule.post(body, request_configuration=config),
        )
        return None

    async def get_user_preferences(
        self,
        *,
        fieldgroups: Optional[str] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetUserPreferencesResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = User_preferencesRequestBuilder.User_preferencesRequestBuilderGetQueryParameters(fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.user_preferences.get(request_configuration=config),
        )

    async def set_user_preferences(
        self,
        body: "SetUserPreferencesRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.user_preferences.patch(body, request_configuration=config),
        )
        return None

