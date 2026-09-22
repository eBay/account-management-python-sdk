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
    from .flat_shipping_rule_type import FlatShippingRuleType
    from .promotional_shipping_rule_type import PromotionalShippingRuleType

@dataclass
class GetCombinedShippingRulesPublicApiResponse(AdditionalDataHolder, Parsable):
    """
    The base response type of the getCombinedShippingRules method. <br><br>All of a seller's calculated, flat, and promotional shipping discount rules defined for an eBay marketplace will be returned in the response, along with the current combined duration value.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container will show one or more calculated shipping rules set up for that seller on that ebay marketplace.<br><br><span class="tablenote"><b>Note:</b> This will not be returned if a calculated handling rule is not set up for that seller on that eBay marketplace
    calculated_handling_rule: Optional[CalculatedHandlingRuleType] = None
    # This container specifies the type of combined-shipping rule applied, such as flat-rate, weight-based, or cost-based.
    calculated_shipping_rule: Optional[CalculatedShippingRuleType] = None
    # This field is represented by one of the values in the <a href="/develop/api/sell/account_api_v2#sell-account_api_v2-combined_shipping_rules-getcombinedshippingrules.getcombinedshippingrulesresponse.combinedduration" target="_blank">CombinedPaymentPeriodEnum</a>.
    combined_duration: Optional[CombinedPaymentPeriodEnum] = None
    # This container will show one or more flat shipping rules set up for that seller on that ebay marketplace.
    flat_shipping_rule: Optional[FlatShippingRuleType] = None
    # This container shows the promotional shipping rule that is currently set up on the seller's account for the eBay marketplace. <br><br>This container will not be returned if no promotional shipping rule is currently set up on the seller's account for the eBay marketplace.
    promotional_shipping_rule: Optional[PromotionalShippingRuleType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetCombinedShippingRulesPublicApiResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetCombinedShippingRulesPublicApiResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetCombinedShippingRulesPublicApiResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum
        from .flat_shipping_rule_type import FlatShippingRuleType
        from .promotional_shipping_rule_type import PromotionalShippingRuleType

        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum
        from .flat_shipping_rule_type import FlatShippingRuleType
        from .promotional_shipping_rule_type import PromotionalShippingRuleType

        fields: dict[str, Callable[[Any], None]] = {
            "calculatedHandlingRule": lambda n : setattr(self, 'calculated_handling_rule', n.get_object_value(CalculatedHandlingRuleType)),
            "calculatedShippingRule": lambda n : setattr(self, 'calculated_shipping_rule', n.get_object_value(CalculatedShippingRuleType)),
            "combinedDuration": lambda n : setattr(self, 'combined_duration', n.get_enum_value(CombinedPaymentPeriodEnum)),
            "flatShippingRule": lambda n : setattr(self, 'flat_shipping_rule', n.get_object_value(FlatShippingRuleType)),
            "promotionalShippingRule": lambda n : setattr(self, 'promotional_shipping_rule', n.get_object_value(PromotionalShippingRuleType)),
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
        writer.write_object_value("flatShippingRule", self.flat_shipping_rule)
        writer.write_object_value("promotionalShippingRule", self.promotional_shipping_rule)
        writer.write_additional_data_value(self.additional_data)
    

