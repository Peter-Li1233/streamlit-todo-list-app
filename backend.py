from unit_config import unit_config
from result import Result

def list_quantities() -> list[str]:
    return list(unit_config.keys())

def list_units(quantity: str) -> list[str]:
    if quantity in unit_config:
        return list(unit_config[quantity].units.keys())
    return []

def convert(quantity: str, from_unit: str, to_unit: str, value: float) -> Result:
    quantity = unit_config.get(quantity)
    from_unit = quantity.units.get(from_unit)
    to_unit = quantity.units.get(to_unit)

    # Two-step conversion: first convert to standard unit, then to target unit
    value_in_to_units = (value * from_unit.value_in_std_units) / to_unit.value_in_std_units
    return Result(from_unit=from_unit, to_unit=to_unit, from_value=value, to_value=value_in_to_units)