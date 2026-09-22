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
    from .marketplace_id_enum import MarketplaceIdEnum
    from .rate import Rate
    from .shipping_option_type_enum import ShippingOptionTypeEnum
    from .shipping_rate_calculation_enum import ShippingRateCalculationEnum

@dataclass
class RateTableDetails(AdditionalDataHolder, Parsable):
    """
    This container includes all information pertaining to a shipping rate table. A successful call returns the requested shipping rate information.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Identifies the eBay marketplace to which the shipping rate table applies.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # The seller-defined name for the shipping rate table. Names must be unique for each table assigned to the same seller, shippingOptionType, and eBay marketplace.<br/><br/><b>Max length:</b> 50
    name: Optional[str] = None
    # The rate calculation type provides three methods of calculating the shipping cost based on the seller's selection/input:<ul><li><b>ITEM</b>: Specifies the flat rate shipping cost that buyers in the specified shipping region will pay. When this option is selected, information specified in the rate table overrides all shipping options/costs that are specified at the listing level. Buyers in the specified regions will only see the services provided in the rate table. Buyers in other regions that are not specified in the rate table will see the shipping services associated with the listing.</li><li><b>WEIGHT</b>: Seller can provide minimum shipping cost and an additional shipping cost per pound. The additional cost will be calculated based on the weight the seller provide at the time of listing. Buyers will see the total shipping cost and won’t see these calculations.  Buyers in the specified regions will only see the services provided in the rate table. Buyers in other regions that were not specified in the rate table, will see the shipping services associated with the listing.</li><li><b>SURCHARGE</b>: Lists surcharges for buyers within specified regions, or indicates a flat amount added to the shipping cost specified within an item's listing. Buyers will see only the total shipping cost as well as shipping services associated with the item's listing. If a SURCHARGE is specified in the rate table for certain regions, buyers in those regions will see the (shipping cost + SURCHARGE) total.</li></ul>
    rate_table_basis: Optional[ShippingRateCalculationEnum] = None
    # A unique, system-generated ID assigned to the shipping rate table when it is initially created.
    rate_table_id: Optional[str] = None
    # An array of rate objects associated with the specified shipping rate table. Each rate object is identified by a unique system-generated ID and defines specific shipping rate information.
    rates: Optional[list[Rate]] = None
    # The region serviced by the shipping rate table. Valid values are:<ul><li><b>DOMESTIC</b>: Indicates that the shipping rate table applies to shipping destinations within the country in which an item has been listed (i.e., the <i>source</i> country).</li><li><b>INTERNATIONAL</b>: Indicates that the shipping rate table applies to shipping destinations outside of the country in which an item has been listed.</li></ul>
    shipping_option_type: Optional[ShippingOptionTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RateTableDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RateTableDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RateTableDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketplace_id_enum import MarketplaceIdEnum
        from .rate import Rate
        from .shipping_option_type_enum import ShippingOptionTypeEnum
        from .shipping_rate_calculation_enum import ShippingRateCalculationEnum

        from .marketplace_id_enum import MarketplaceIdEnum
        from .rate import Rate
        from .shipping_option_type_enum import ShippingOptionTypeEnum
        from .shipping_rate_calculation_enum import ShippingRateCalculationEnum

        fields: dict[str, Callable[[Any], None]] = {
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "rateTableBasis": lambda n : setattr(self, 'rate_table_basis', n.get_enum_value(ShippingRateCalculationEnum)),
            "rateTableId": lambda n : setattr(self, 'rate_table_id', n.get_str_value()),
            "rates": lambda n : setattr(self, 'rates', n.get_collection_of_object_values(Rate)),
            "shippingOptionType": lambda n : setattr(self, 'shipping_option_type', n.get_enum_value(ShippingOptionTypeEnum)),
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
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("rateTableBasis", self.rate_table_basis)
        writer.write_str_value("rateTableId", self.rate_table_id)
        writer.write_collection_of_object_values("rates", self.rates)
        writer.write_enum_value("shippingOptionType", self.shipping_option_type)
        writer.write_additional_data_value(self.additional_data)
    

