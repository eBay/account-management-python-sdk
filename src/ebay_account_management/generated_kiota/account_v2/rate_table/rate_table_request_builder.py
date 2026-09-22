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

from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_rate_table_item_request_builder import WithRate_table_ItemRequestBuilder

class Rate_tableRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /rate_table
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Rate_tableRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/rate_table", path_parameters)
    
    def by_rate_table_id(self,rate_table_id: str) -> WithRate_table_ItemRequestBuilder:
        """
        Gets an item from the ebay_account_management.generated_kiota.account_v2.rate_table.item collection
        param rate_table_id: This path parameter is the unique identifier for the shipping rate table to retrieve.<br/><br/> Use the <a href="/develop/api/sell/account_api#sell-account_api-rate_table-getratetables" target="_blank">getRateTables</a> method of the <a href="/develop/api/sell/account_api" target="_blank">Account API v1</a> to retrieve rate table IDs.
        Returns: WithRate_table_ItemRequestBuilder
        """
        if rate_table_id is None:
            raise TypeError("rate_table_id cannot be null.")
        from .item.with_rate_table_item_request_builder import WithRate_table_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["rate_table_id"] = rate_table_id
        return WithRate_table_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    

