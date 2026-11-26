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
    from .return_method_enum import ReturnMethodEnum
    from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
    from .time_duration import TimeDuration

@dataclass
class InternationalReturnOverrideType(AdditionalDataHolder, Parsable):
    """
    This type defines the fields for a seller's international return policy. Sellers have the ability to set separate domestic and international return policies, but if an international return policy is not set, the same return policy settings specified for the domestic return policy are also used for returns for international buyers. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field sets/indicates if the seller offers replacement items to the buyer in the case of an international return. The buyer must be willing to accept a replacement item; otherwise, the seller will need to issue a refund for a return.
    return_method: Optional[ReturnMethodEnum] = None
    # This container indicates the number of calendar days that the buyer has to return an item. The return period begins when the item is marked "delivered" at the buyer's specified ship-to location.  <br><br>You must set the value to one that's accepted by the marketplace and category where the item is listed. Most categories support 30-day and 60-day return periods. For a definitive list of return periods for one or more categories, call <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getreturnpolicies">getReturnPolicies</a> method of the <b>Metadata API</b>. <br><br>The <b>TimeDuration</b> type is used to set/indicate the return period, and you set the <b>unit</b> value to <code>DAY</code> and the <b>value</b> field to either <code>30</code> or <code>60</code> (or other value, as appropriate).  <br><br>Note that this value cannot be modified if the listing has bids or sales, or if the listing ends within 12 hours.  <br><br>This field is conditionally required if the <b>internationalOverride.returnsAccepted</b> field is set to <code>true</code>.
    return_period: Optional[TimeDuration] = None
    # This field indicates who is responsible for paying for the shipping charges for returned items. The field can be set to either <code>BUYER</code> or <code>SELLER</code>.  <br><br>Depending on the return policy and specifics of the return, either the buyer or the seller can be responsible for the return shipping costs. Note that the seller is always responsible for return shipping costs for 'significantly not as described' (SNAD) issues.  <br><br>This field is conditionally required if the <b>internationalOverride.returnsAccepted</b> field is set to <code>true</code>.
    return_shipping_cost_payer: Optional[ReturnShippingCostPayerEnum] = None
    # If set to <code>true</code>, the seller accepts international returns. If set to <code>false</code>, the seller does not accept international returns.  <br><br>This field is conditionally required if the seller chooses to have a separate international return policy.
    returns_accepted: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InternationalReturnOverrideType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InternationalReturnOverrideType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InternationalReturnOverrideType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .return_method_enum import ReturnMethodEnum
        from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
        from .time_duration import TimeDuration

        from .return_method_enum import ReturnMethodEnum
        from .return_shipping_cost_payer_enum import ReturnShippingCostPayerEnum
        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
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
        writer.write_enum_value("returnMethod", self.return_method)
        writer.write_object_value("returnPeriod", self.return_period)
        writer.write_enum_value("returnShippingCostPayer", self.return_shipping_cost_payer)
        writer.write_bool_value("returnsAccepted", self.returns_accepted)
        writer.write_additional_data_value(self.additional_data)
    

