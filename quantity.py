from dataclasses import dataclass

from unit import Unit

@dataclass
class Quantity:
    std_unit: str
    units: dict[str, Unit]
    