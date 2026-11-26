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
class ReturnPolicy(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>returnPolicy</b> response container, a container which defines a seller's return business policy for a specific marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container indicates which category group that the return policy applies to.<br><br><span class="tablenote"><b>Note</b>: Return business policies are not applicable to motor vehicle listings, so the <b>categoryTypes.name</b> value will always be <code>ALL_EXCLUDING_MOTORS_VEHICLES</code> for return business policies.</span>
    category_types: Optional[list[CategoryType]] = None
    # A seller-defined description of the return business policy. This description is only for the seller's use, and is not exposed on any eBay pages.  <br><br><b>Max length</b>: 250
    description: Optional[str] = None
    # <p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is deprecated, since eBay no longer supports extended holiday returns. Any value supplied in this field is neither read nor returned.</p> 
    extended_holiday_returns_offered: Optional[bool] = None
    # This container shows the seller's international return policy settings. This container is only returned if the seller has set a separate international return policy for the business policy. International return policies are optional, even if the seller ships to international locations. If a separate international return policy is not set, all of the domestic return policy settings also apply to international orders.
    international_override: Optional[InternationalReturnOverrideType] = None
    # The ID of the eBay marketplace to which this return business policy applies.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A seller-defined name for this return business policy. Names must be unique for policies assigned to the same marketplace.<br><br><b>Max length:</b> 64
    name: Optional[str] = None
    # This field indicates the refund method offered by the seller. Its value will be <code>MONEY_BACK</code> unless the seller is enabled for <b>Click and Collect</b>, and then it might be <code>MERCHANDISE_CREDIT</code>. Getting their money back for returned items is always an option for buyers, regardless of what the seller sets in this field.
    refund_method: Optional[RefundMethodEnum] = None
    # <p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is deprecated, since eBay no longer allows sellers to charge a restocking fee for buyer remorse returns. If this field is included, it is ignored and it is no longer returned.</p>
    restocking_fee_percentage: Optional[str] = None
    # This text-based field provides more details on seller-specified return instructions. This field is only returned if set for the return business policy.<br><p class="tablenote"><span  style="color: #dd1e31;"><b>Important!</b></span> This field is no longer supported on many eBay marketplaces. To see if a marketplace and eBay category does support this field, call <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getreturnpolicies">getReturnPolicies</a> method of the <b>Metadata API</b>. Then you will look for the <b>policyDescriptionEnabled</b> field with a value of <code>true</code> for the eBay category.</span></p><br><b>Max length</b>: 5000 (8000 for DE)
    return_instructions: Optional[str] = None
    # This field is only returned if the seller is willing to offer a replacement item as an alternative to 'Money Back'.
    return_method: Optional[ReturnMethodEnum] = None
    # This container indicates the number of calendar days that the buyer has to return an item. The return period begins when the item is marked "delivered" at the buyer's specified ship-to location.  <br><br>Most categories support 30-day and 60-day return periods.<br><br><span class="tablenote"><b>Note</b>: Unless the seller has set a separate international return policy through the <b>internationalOverride</b> container, this return period will be valid for domestic and international returns (if the seller ships internationally).</span>
    return_period: Optional[TimeDuration] = None
    # A unique eBay-assigned ID for a return business policy. This ID is generated when the policy is created.
    return_policy_id: Optional[str] = None
    # This field indicates who is responsible for paying for the shipping charges for returned items. The field can be set to either <code>BUYER</code> or <code>SELLER</code>.  <br><br>Depending on the return policy and specifics of the return, either the buyer or the seller can be responsible for the return shipping costs. Note that the seller is always responsible for return shipping costs for SNAD-related issues.
    return_shipping_cost_payer: Optional[ReturnShippingCostPayerEnum] = None
    # If this field is returned as <code>true</code>, the seller accepts returns. If set to <code>false</code>, the seller does not accept returns.<br><br><span class="tablenote"><strong>Note:</strong> Top-Rated sellers must accept item returns and the <b>handlingTime</b> should be set to zero days or one day for a listing to receive a Top-Rated Plus badge on the View Item or search result pages. For more information on eBay's Top-Rated seller program, see <a href="https://pages.ebay.com/help/sell/top-rated.html ">Becoming a Top Rated Seller and qualifying for Top Rated Plus benefits</a>.</span>
    returns_accepted: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReturnPolicy:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReturnPolicy
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReturnPolicy()
    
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
            "returnPolicyId": lambda n : setattr(self, 'return_policy_id', n.get_str_value()),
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
        writer.write_str_value("returnPolicyId", self.return_policy_id)
        writer.write_enum_value("returnShippingCostPayer", self.return_shipping_cost_payer)
        writer.write_bool_value("returnsAccepted", self.returns_accepted)
        writer.write_additional_data_value(self.additional_data)
    

