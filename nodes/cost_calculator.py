from typing import Any

from config.materials import MATERIALS


def calculate_material_cost(
    material_name: str,
    quantity: float,
) -> dict[str, Any]:
    """
    Calculate material and labor cost for one material.

    Args:
        material_name:
            Name of the material from MATERIALS.

        quantity:
            Required quantity in the material's unit.

    Returns:
        Dictionary containing quantity, material cost,
        labor cost and total cost.
    """

    if material_name not in MATERIALS:
        raise ValueError(
            f"Unknown material: {material_name}"
        )

    if quantity < 0:
        raise ValueError(
            "Quantity cannot be negative."
        )

    material = MATERIALS[material_name]

    rate = material["rate"]
    labor_rate = material["labor_rate"]
    unit = material["unit"]

    material_cost = quantity * rate
    labor_cost = quantity * labor_rate
    total_cost = material_cost + labor_cost

    return {
        "material_name": material_name,
        "quantity": round(quantity, 2),
        "unit": unit,
        "rate": rate,
        "labor_rate": labor_rate,
        "material_cost": round(material_cost, 2),
        "labor_cost": round(labor_cost, 2),
        "total_cost": round(total_cost, 2),
    }


def calculate_total_cost(
    material_requirements: list[dict[str, Any]],
) -> dict[str, Any]:
    """
    Calculate the total renovation cost.

    Args:
        material_requirements:
            List containing material name and required quantity.

    Example:
        [
            {
                "material_name": "Exterior Paint",
                "quantity": 5.5
            },
            {
                "material_name": "Stone Cladding",
                "quantity": 100
            }
        ]

    Returns:
        Complete cost breakdown and totals.
    """

    breakdown = []

    total_material_cost = 0.0
    total_labor_cost = 0.0

    for requirement in material_requirements:

        material_name = requirement["material_name"]
        quantity = float(requirement["quantity"])

        result = calculate_material_cost(
            material_name=material_name,
            quantity=quantity,
        )

        breakdown.append(result)

        total_material_cost += result["material_cost"]
        total_labor_cost += result["labor_cost"]

    total_cost = (
        total_material_cost +
        total_labor_cost
    )

    return {
        "breakdown": breakdown,
        "total_material_cost": round(
            total_material_cost,
            2,
        ),
        "total_labor_cost": round(
            total_labor_cost,
            2,
        ),
        "total_cost": round(
            total_cost,
            2,
        ),
    }

def cost_calculator_node(
    state: dict[str, Any],
) -> dict[str, Any]:

    cost_result = calculate_total_cost(
        material_requirements=state[
            "material_requirements"
        ]
    )

    return {
        "cost_result": cost_result
    }