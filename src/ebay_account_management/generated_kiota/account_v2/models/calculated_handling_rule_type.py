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
    from .amount import Amount
    from .combined_shipping_rule_type_handling_enum import CombinedShippingRuleTypeHandlingEnum

@dataclass
class CalculatedHandlingRuleType(AdditionalDataHolder, Parsable):
    """
    This type defines the structure for calculated handling fee discounts applicable when combining multiple orders.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration value specifies the type of combined-shipping rule applied to handling fees (for example, weight-based, flat-rate, or percentage-based calculation method). 
    combined_shipping_rule_type: Optional[CombinedShippingRuleTypeHandlingEnum] = None
    # This container specifies the additional monetary charge applied for each extra item included in a combined shipment.
    each_additional_amount: Optional[Amount] = None
    # This container represents the fixed monetary discount deducted from the total shipping cost for each additional item in a combined shipment.
    each_additional_amount_off_shipping_cost: Optional[Amount] = None
    # This integer specifies the percentage discount applied to the total shipping cost for each additional item in a combined shipment.
    each_additional_percent_off_shipping_cost: Optional[float] = None
    # This container represents the handling fee charged for processing a combined order, if applicable.
    order_handling_amount: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CalculatedHandlingRuleType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CalculatedHandlingRuleType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CalculatedHandlingRuleType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .combined_shipping_rule_type_handling_enum import CombinedShippingRuleTypeHandlingEnum

        from .amount import Amount
        from .combined_shipping_rule_type_handling_enum import CombinedShippingRuleTypeHandlingEnum

        fields: dict[str, Callable[[Any], None]] = {
            "combinedShippingRuleType": lambda n : setattr(self, 'combined_shipping_rule_type', n.get_enum_value(CombinedShippingRuleTypeHandlingEnum)),
            "eachAdditionalAmount": lambda n : setattr(self, 'each_additional_amount', n.get_object_value(Amount)),
            "eachAdditionalAmountOffShippingCost": lambda n : setattr(self, 'each_additional_amount_off_shipping_cost', n.get_object_value(Amount)),
            "eachAdditionalPercentOffShippingCost": lambda n : setattr(self, 'each_additional_percent_off_shipping_cost', n.get_float_value()),
            "orderHandlingAmount": lambda n : setattr(self, 'order_handling_amount', n.get_object_value(Amount)),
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
        writer.write_enum_value("combinedShippingRuleType", self.combined_shipping_rule_type)
        writer.write_object_value("eachAdditionalAmount", self.each_additional_amount)
        writer.write_object_value("eachAdditionalAmountOffShippingCost", self.each_additional_amount_off_shipping_cost)
        writer.write_float_value("eachAdditionalPercentOffShippingCost", self.each_additional_percent_off_shipping_cost)
        writer.write_object_value("orderHandlingAmount", self.order_handling_amount)
        writer.write_additional_data_value(self.additional_data)
    

