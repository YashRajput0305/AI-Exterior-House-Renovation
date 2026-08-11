from typing import Any

from config.materials import MATERIALS


def calculate_material_requirements(
    area_estimates: dict[str, float],
    material_selections: list[dict[str, Any]],
) -> list[dict[str, Any]]:

    requirements = []

    for selection in material_selections:

        region_name = selection["region_name"]
        material_name = selection["material_name"]

        if material_name == "NA":
            continue

        if material_name not in MATERIALS:
            raise ValueError(
                f"Unknown material: {material_name}"
            )

        area = area_estimates.get(
            region_name,
            0,
        )


        material = MATERIALS[material_name]

        coverage = material["coverage"]

        if coverage:
            quantity = area / coverage
        else:
            quantity = area

        requirements.append(
            {
                "region_name": region_name,
                "material_name": material_name,
                "quantity": round(quantity, 2),
            }
        )

    return requirements


# =====================================================
# LangGraph Node
# =====================================================

def material_requirement_node(
    state: dict[str, Any],
) -> dict[str, Any]:

    requirements = calculate_material_requirements(
        area_estimates=state["area_estimates"],
        material_selections=state.get(
            "material_selections",
            [],
        ),
    )

    return {
        "material_requirements": requirements
    }