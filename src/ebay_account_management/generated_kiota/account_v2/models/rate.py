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
    from .shipping_category_enum import ShippingCategoryEnum

@dataclass
class Rate(AdditionalDataHolder, Parsable):
    """
    This container details shipping rate information identified by a unique rate ID. A successful call returns the requested shipping rate information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An additional shipping cost added to the base shipping rate (i.e., <b>shippingCost</b>).<br/><br/>This amount applies only to the following <b>rateTableBasis</b> options:<ul><li><b>WEIGHT</b>: This is a cost per unit weight and is calculated using the weight of the item(s) being shipped.</li><li><b>SURCHARGE</b>: This is a flat amount that is added to the base shipping rate.</li></ul>This field is returned only when it is applicable to the specified rate ID.
    additional_cost: Optional[Amount] = None
    # The unique identifier for rate information.<br/><br/><span class="tablenote"><strong>Note:</strong> This is a string that is automatically assigned by the system when a rate object is created.</span>
    rate_id: Optional[str] = None
    # Indicates the level of shipping service to which the shipping rate information applies.<br/><br/>Available shipping categories are:<ul><li><b>ONE_DAY</b>: <i>This option is not supported when <b>shippingOptionType</b> is INTERNATIONAL.</i> </li><li><b>EXPEDITED</b></li><li><b>STANDARD</b></li><li><b>ECONOMY</b></li><li><b>EXPRESS</b>: <i>This option is supported only when <b>MarketplaceId</b> is <code>EBAY_DE</code> (Germany)</i></li></ul>
    shipping_category: Optional[ShippingCategoryEnum] = None
    # Specifies the base shipping rate for an item.<br/><br/>This amount applies only to the following <b>rateTableBasis</b> options:<ul><li><b>ITEM</b>: This is a flat rate shipping cost per item being shipped.</li><li><b>WEIGHT</b>: This is a cost per unit weight and is calculated using the weight of the item(s) being shipped.</li></ul>
    shipping_cost: Optional[Amount] = None
    # An array of Region names to which the shipping rate information applies.<br/><br/>Returned values may be:<ul><li>Geographical Regions (e.g., <code>Worldwide</code>, <code>Europe</code>, and <code>Middle East</code>)</li><li>Individual countries identified by a two-letter code such as <code>US</code> (United States), <code>CA</code> (Canada), and <code>GB</code> (United Kingdom)</li><li>US states and/or Canadian provinces identified by a two-letter code such as <code>NY</code> (New York) or <code>SK</code> (Saskatchewan)</li><li>Domestic Regions such as <code>AK/HI</code> (Alaska/Hawaii)</li></ul>
    shipping_region_names: Optional[list[str]] = None
    # An enum value that indicates the shipping service used for the specified shipping rate. These enum values align with <b>ShippingService</b> metadata returned by a <b>GeteBayDetails</b> call with <b>DetailName</b> set to <code>shippingServiceDetails</code>.
    shipping_service_code: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Rate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Rate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Rate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .shipping_category_enum import ShippingCategoryEnum

        from .amount import Amount
        from .shipping_category_enum import ShippingCategoryEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalCost": lambda n : setattr(self, 'additional_cost', n.get_object_value(Amount)),
            "rateId": lambda n : setattr(self, 'rate_id', n.get_str_value()),
            "shippingCategory": lambda n : setattr(self, 'shipping_category', n.get_enum_value(ShippingCategoryEnum)),
            "shippingCost": lambda n : setattr(self, 'shipping_cost', n.get_object_value(Amount)),
            "shippingRegionNames": lambda n : setattr(self, 'shipping_region_names', n.get_collection_of_primitive_values(str)),
            "shippingServiceCode": lambda n : setattr(self, 'shipping_service_code', n.get_str_value()),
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
        writer.write_object_value("additionalCost", self.additional_cost)
        writer.write_str_value("rateId", self.rate_id)
        writer.write_enum_value("shippingCategory", self.shipping_category)
        writer.write_object_value("shippingCost", self.shipping_cost)
        writer.write_collection_of_primitive_values("shippingRegionNames", self.shipping_region_names)
        writer.write_str_value("shippingServiceCode", self.shipping_service_code)
        writer.write_additional_data_value(self.additional_data)
    

