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
"""Typed Finances REST wrapper.

One method per operationId, delegating to the generated Kiota
`FinancesApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.account_management_configuration import (
    AccountManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.finances.billing_activity.billing_activity_request_builder import (
    Billing_activityRequestBuilder,
)
from ...generated_kiota.finances.finances_api_client import FinancesApiClient
from ...generated_kiota.finances.order_earnings.order_earnings_request_builder import (
    Order_earningsRequestBuilder,
)
from ...generated_kiota.finances.order_earnings_summary.order_earnings_summary_request_builder import (
    Order_earnings_summaryRequestBuilder,
)
from ...generated_kiota.finances.payout.payout_request_builder import (
    PayoutRequestBuilder,
)
from ...generated_kiota.finances.payout_summary.payout_summary_request_builder import (
    Payout_summaryRequestBuilder,
)
from ...generated_kiota.finances.transaction.transaction_request_builder import (
    TransactionRequestBuilder,
)
from ...generated_kiota.finances.transaction_summary.transaction_summary_request_builder import (
    Transaction_summaryRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.finances.models.billing_activity_response import (
        BillingActivityResponse,
    )
    from ...generated_kiota.finances.models.order_earning import OrderEarning
    from ...generated_kiota.finances.models.order_earnings import OrderEarnings
    from ...generated_kiota.finances.models.order_earnings_summary import (
        OrderEarningsSummary,
    )
    from ...generated_kiota.finances.models.payout import Payout
    from ...generated_kiota.finances.models.payout_summary_response import (
        PayoutSummaryResponse,
    )
    from ...generated_kiota.finances.models.payouts import Payouts
    from ...generated_kiota.finances.models.seller_funds_summary_response import (
        SellerFundsSummaryResponse,
    )
    from ...generated_kiota.finances.models.transaction_summary_response import (
        TransactionSummaryResponse,
    )
    from ...generated_kiota.finances.models.transactions import Transactions
    from ...generated_kiota.finances.models.transfer import Transfer

class FinancesClient(KiotaRestClient):
    def __init__(self, kiota: FinancesApiClient, config: AccountManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_order_earnings(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        filter: Optional[list[str]] = None,
        sort: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderEarnings"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Order_earningsRequestBuilder.Order_earningsRequestBuilderGetQueryParameters(limit=limit, offset=offset, filter=filter, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.order_earnings.get(request_configuration=config),
        )

    async def get_order_earnings_by_id(
        self,
        order_id: str,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderEarning"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.order_earnings.by_order_id(order_id).get(request_configuration=config),
        )

    async def get_order_earnings_summary(
        self,
        *,
        filter: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderEarningsSummary"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Order_earnings_summaryRequestBuilder.Order_earnings_summaryRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.order_earnings_summary.get(request_configuration=config),
        )

    async def get_payout(
        self,
        payout_id: str,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Payout"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.payout.by_payout_id(payout_id).get(request_configuration=config),
        )

    async def get_payouts(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        filter: Optional[list[str]] = None,
        sort: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Payouts"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = PayoutRequestBuilder.PayoutRequestBuilderGetQueryParameters(limit=limit, offset=offset, filter=filter, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.payout.get(request_configuration=config),
        )

    async def get_payout_summary(
        self,
        *,
        filter: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PayoutSummaryResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Payout_summaryRequestBuilder.Payout_summaryRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.payout_summary.get(request_configuration=config),
        )

    async def get_seller_funds_summary(
        self,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SellerFundsSummaryResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.seller_funds_summary.get(request_configuration=config),
        )

    async def get_transactions(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        filter: Optional[list[str]] = None,
        sort: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Transactions"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = TransactionRequestBuilder.TransactionRequestBuilderGetQueryParameters(limit=limit, offset=offset, filter=filter, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.transaction.get(request_configuration=config),
        )

    async def get_transaction_summary(
        self,
        *,
        filter: Optional[list[str]] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TransactionSummaryResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = Transaction_summaryRequestBuilder.Transaction_summaryRequestBuilderGetQueryParameters(filter=filter)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.transaction_summary.get(request_configuration=config),
        )

    async def get_transfer(
        self,
        transfer_id: str,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Transfer"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.transfer.by_transfer_id(transfer_id).get(request_configuration=config),
        )

    async def get_billing_activities(
        self,
        *,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BillingActivityResponse"]:
        extra_headers: dict[str, str] = {}
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        query_parameters = Billing_activityRequestBuilder.Billing_activityRequestBuilderGetQueryParameters(filter=filter, limit=limit, offset=offset, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.billing_activity.get(request_configuration=config),
        )

