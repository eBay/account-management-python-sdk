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
    from .combined_shipping_rule import CombinedShippingRule
    from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

@dataclass
class CalculatedShippingRuleType(AdditionalDataHolder, Parsable):
    """
    This type describes calculated discount rules determining total shipping cost reductions for combined items.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container defines the type of combined-shipping rule applied to calculate discounts, such as weight-based, percentage-based, or flat-rate models.
    combined_shipping_rule_type: Optional[CombinedShippingRuleTypeEnum] = None
    # This array lists the discount rules applied to combined shipments, detailing calculation methods and rule identifiers. <br><br>When used by a create call, there won't be any rule ID.
    combined_shipping_rules: Optional[list[CombinedShippingRule]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CalculatedShippingRuleType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CalculatedShippingRuleType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CalculatedShippingRuleType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .combined_shipping_rule import CombinedShippingRule
        from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

        from .combined_shipping_rule import CombinedShippingRule
        from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "combinedShippingRuleType": lambda n : setattr(self, 'combined_shipping_rule_type', n.get_enum_value(CombinedShippingRuleTypeEnum)),
            "combinedShippingRules": lambda n : setattr(self, 'combined_shipping_rules', n.get_collection_of_object_values(CombinedShippingRule)),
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
        writer.write_collection_of_object_values("combinedShippingRules", self.combined_shipping_rules)
        writer.write_additional_data_value(self.additional_data)
    

