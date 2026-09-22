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
    from .calculated_handling_rule_type import CalculatedHandlingRuleType
    from .calculated_shipping_rule_type import CalculatedShippingRuleType
    from .combined_payment_period_enum import CombinedPaymentPeriodEnum

@dataclass
class UpdateCalculatedShippingRulesRequest(AdditionalDataHolder, Parsable):
    """
    This type is used to update calculated shipping rules.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container specifies the calculated handling rule that determines how handling fees are automatically computed based on order weight, quantity, or value in a combined shipment.
    calculated_handling_rule: Optional[CalculatedHandlingRuleType] = None
    # This container defines the calculated shipping rule that determines shipping costs or discounts based on factors such as total weight, price, or item count in a combined order.
    calculated_shipping_rule: Optional[CalculatedShippingRuleType] = None
    # This enumerated value specifies the duration within which multiple unpaid orders may be combined into a single invoice, represented by one of the values in <a href="/develop/api/sell/account_api_v2#sell-account_api_v2-combined_shipping_rules-getcombinedshippingrules.getcombinedshippingrulesresponse.combinedduration" target="_blank">CombinedPaymentPeriodEnum</a>.
    combined_duration: Optional[CombinedPaymentPeriodEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateCalculatedShippingRulesRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateCalculatedShippingRulesRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateCalculatedShippingRulesRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum

        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum

        fields: dict[str, Callable[[Any], None]] = {
            "calculatedHandlingRule": lambda n : setattr(self, 'calculated_handling_rule', n.get_object_value(CalculatedHandlingRuleType)),
            "calculatedShippingRule": lambda n : setattr(self, 'calculated_shipping_rule', n.get_object_value(CalculatedShippingRuleType)),
            "combinedDuration": lambda n : setattr(self, 'combined_duration', n.get_enum_value(CombinedPaymentPeriodEnum)),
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
        writer.write_object_value("calculatedHandlingRule", self.calculated_handling_rule)
        writer.write_object_value("calculatedShippingRule", self.calculated_shipping_rule)
        writer.write_enum_value("combinedDuration", self.combined_duration)
        writer.write_additional_data_value(self.additional_data)
    

