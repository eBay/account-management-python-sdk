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
    from .reference_type_enum import ReferenceTypeEnum

@dataclass
class Reference(AdditionalDataHolder, Parsable):
    """
    This field is returned for NON_SALE_CHARGE transactions that contain non-transactional seller fees.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The identifier of the transaction as specified by the <strong>referenceType</strong>. For example, with a <strong>referenceType</strong> of <strong>item_id</strong>, the <strong>referenceId</strong> refers to a unique item. This item may have several <code>NON_SALE_CHARGE</code> transactions.
    reference_id: Optional[str] = None
    # An enumeration value that identifies the reference type associated with the <strong>referenceId</strong>.
    reference_type: Optional[ReferenceTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Reference:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Reference
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Reference()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .reference_type_enum import ReferenceTypeEnum

        from .reference_type_enum import ReferenceTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "referenceId": lambda n : setattr(self, 'reference_id', n.get_str_value()),
            "referenceType": lambda n : setattr(self, 'reference_type', n.get_enum_value(ReferenceTypeEnum)),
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
        writer.write_str_value("referenceId", self.reference_id)
        writer.write_enum_value("referenceType", self.reference_type)
        writer.write_additional_data_value(self.additional_data)
    

