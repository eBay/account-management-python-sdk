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
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .category_type import CategoryType
    from .international_return_override_type import InternationalReturnOverrideType
    from .marketplace_id_enum import MarketplaceIdEnum
    from .refund_method_enum import RefundMethodEnum
    from .return_method_enum import ReturnMethodEnum
    from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
    from .time_duration import TimeDuration

@dataclass
class ReturnPolicyRequest(AdditionalDataHolder, Parsable):
    """
    This root container defines a seller's return business policy for a specific marketplace and category group. This type is used when creating or updating a return business policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container indicates which category group that the return policy applies to.<br><br><span class="tablenote"><b>Note</b>: Return business policies are not applicable to motor vehicle listings, so the <b>categoryTypes.name</b> value must be set to <code>ALL_EXCLUDING_MOTORS_VEHICLES</code> for return business policies.</span>
    category_types: Optional[list[CategoryType]] = None
    # A seller-defined description of the return business policy. This description is only for the seller's use, and is not exposed on any eBay pages.  <br><br><b>Max length</b>: 250
    description: Optional[str] = None
    # <p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is deprecated, since eBay no longer supports extended holiday returns. Any value supplied in this field is neither read nor returned.</p> 
    extended_holiday_returns_offered: Optional[bool] = None
    # This container is used by the seller to specify a separate  international return policy. If a separate international return policy is not defined by a seller, all of the domestic return policy settings will also apply to international orders.
    international_override: Optional[InternationalReturnOverrideType] = None
    # The ID of the eBay marketplace to which this return business policy applies. 
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A seller-defined name for this return business policy. Names must be unique for policies assigned to the same marketplace. <br><br><b>Max length</b>: 64
    name: Optional[str] = None
    # This field sets the refund method to use for returned items. Its value defaults to <code>MONEY_BACK</code> if omitted, so this field is only needed for <b>Click and Collect</b> items where the seller is willing to offer merchandise credit as an additional refund method to buyers. Getting their money back for returned items is always an option for buyers, regardless of what the seller sets in this field.<p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> If this field is not included in a return business policy, it will default to <code>MONEY_BACK</code>.</p>
    refund_method: Optional[RefundMethodEnum] = None
    # <p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is deprecated, since eBay no longer allows sellers to charge a restocking fee for buyer remorse returns. If this field is included, it is ignored.</p>
    restocking_fee_percentage: Optional[str] = None
    # This text-based field provides more details on seller-specified return instructions. <br><p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is no longer supported on many eBay marketplaces. To see if a marketplace and eBay category does support this field, call <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getreturnpolicies">getReturnPolicies</a> method of the <b>Metadata API</b>. Then you will look for the <b>policyDescriptionEnabled</b> field with a value of <code>true</code> for the eBay category.</span></p><br><b>Max length</b>: 5000 (8000 for DE)
    return_instructions: Optional[str] = None
    # This field can be used if the seller is willing and able to offer a replacement item as an alternative to 'Money Back'.
    return_method: Optional[ReturnMethodEnum] = None
    # This container is used to specify the number of days that the buyer has to return an item. The return period begins when the item is marked "delivered" at the buyer's specified ship-to location.  <br><br>You must set the value to one that's accepted by the marketplace and category where the item is listed. Most categories support 30-day and 60-day return periods.  <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Eligible Parts & Accessories (P&A) listings require sellers to offer buyers free returns with a minimum return period of 30 days. See <a href="/api-docs/user-guides/static/trading-user-guide/ebay-motors-parts-accessories-easy-returns.html"  target="_blank">Support for easy returns in Parts and Accessories</a> for details.</span></p> <br>For a definitive list of return periods for one or more categories, call <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getreturnpolicies">getReturnPolicies</a> method of the <b>Metadata API</b>.<br><br>The return period is set using the <b>TimeDuration</b> type, where you set <b>unit</b> to <code>DAY</code> and <b>value</b> to either <code>30</code> or <code>60</code> (or other value, as appropriate).  <br><br>Note that this value cannot be modified if the listing has bids or sales, or if the listing ends within 12 hours.  <br><br><i>Required if </i> <b>returnsAccepted</b> is set to <code>true</code>.
    return_period: Optional[TimeDuration] = None
    # This field indicates who is responsible for paying for the shipping charges for returned items. The field can be set to either <code>BUYER</code> or <code>SELLER</code>. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Eligible Parts & Accessories (P&A) listings require sellers to offer buyers free returns with a minimum return period of 30 days. See <a href="/api-docs/user-guides/static/trading-user-guide/ebay-motors-parts-accessories-easy-returns.html"  target="_blank">Support for easy returns in Parts and Accessories</a> for details.</span></p> <br>Depending on the return policy and specifics of the return, either the buyer or the seller can be responsible for the return shipping costs. Note that the seller is always responsible for return shipping costs for SNAD-related issues.  <br><br>This field is conditionally required if <b>returnsAccepted</b> is set to <code>true</code>.
    return_shipping_cost_payer: Optional[ReturnShippingCostPayerEnum] = None
    # If set to <code>true</code>, the seller accepts returns. If set to <code>false</code>, the seller does not accept returns.<br><p><span class="tablenote"><strong>Note:</strong>Top-Rated sellers must accept item returns and the <b>handlingTime</b> should be set to zero days or one day for a listing to receive a Top-Rated Plus badge on the View Item or search result pages. For more information on eBay's Top-Rated seller program, see <a href="http://pages.ebay.com/help/sell/top-rated.html ">Becoming a Top Rated Seller and qualifying for Top Rated Plus benefits</a>.</span></p>
    returns_accepted: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReturnPolicyRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReturnPolicyRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReturnPolicyRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .category_type import CategoryType
        from .international_return_override_type import InternationalReturnOverrideType
        from .marketplace_id_enum import MarketplaceIdEnum
        from .refund_method_enum import RefundMethodEnum
        from .return_method_enum import ReturnMethodEnum
        from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
        from .time_duration import TimeDuration

        from .category_type import CategoryType
        from .international_return_override_type import InternationalReturnOverrideType
        from .marketplace_id_enum import MarketplaceIdEnum
        from .refund_method_enum import RefundMethodEnum
        from .return_method_enum import ReturnMethodEnum
        from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
            "categoryTypes": lambda n : setattr(self, 'category_types', n.get_collection_of_object_values(CategoryType)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "extendedHolidayReturnsOffered": lambda n : setattr(self, 'extended_holiday_returns_offered', n.get_bool_value()),
            "internationalOverride": lambda n : setattr(self, 'international_override', n.get_object_value(InternationalReturnOverrideType)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "refundMethod": lambda n : setattr(self, 'refund_method', n.get_enum_value(RefundMethodEnum)),
            "restockingFeePercentage": lambda n : setattr(self, 'restocking_fee_percentage', n.get_str_value()),
            "returnInstructions": lambda n : setattr(self, 'return_instructions', n.get_str_value()),
            "returnMethod": lambda n : setattr(self, 'return_method', n.get_enum_value(ReturnMethodEnum)),
            "returnPeriod": lambda n : setattr(self, 'return_period', n.get_object_value(TimeDuration)),
            "returnShippingCostPayer": lambda n : setattr(self, 'return_shipping_cost_payer', n.get_enum_value(ReturnShippingCostPayerEnum)),
            "returnsAccepted": lambda n : setattr(self, 'returns_accepted', n.get_bool_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("categoryTypes", self.category_types)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("extendedHolidayReturnsOffered", self.extended_holiday_returns_offered)
        writer.write_object_value("internationalOverride", self.international_override)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("refundMethod", self.refund_method)
        writer.write_str_value("restockingFeePercentage", self.restocking_fee_percentage)
        writer.write_str_value("returnInstructions", self.return_instructions)
        writer.write_enum_value("returnMethod", self.return_method)
        writer.write_object_value("returnPeriod", self.return_period)
        writer.write_enum_value("returnShippingCostPayer", self.return_shipping_cost_payer)
        writer.write_bool_value("returnsAccepted", self.returns_accepted)
        writer.write_additional_data_value(self.additional_data)
    

