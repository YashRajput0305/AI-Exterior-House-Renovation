from typing import Any

from config.materials import MATERIALS


def validate_material_selections(
    detected_regions: list[dict[str, Any]],
    material_selections: list[dict[str, Any]],
) -> list[dict[str, Any]]:

    detected_region_names = {
        region["region_name"]
        for region in detected_regions
        if region.get("region_type") == "facade"
    }

    validated_selections = []

    for selection in material_selections:

        region_name = selection.get("region_name")
        material_name = selection.get("material_name")

        # --------------------------------------------------
        # Validate region
        # --------------------------------------------------

        if region_name not in detected_region_names:
            raise ValueError(
                f"Region '{region_name}' was not detected "
                f"as a facade region."
            )

        # --------------------------------------------------
        # Validate material
        # --------------------------------------------------

        if material_name == "NA":
            validated_selections.append(
                {
                    "region_name": region_name,
                    "material_name": "NA",
                }
            )
            continue

        if material_name not in MATERIALS:
            raise ValueError(
                f"Unknown material: '{material_name}'. "
                f"Available materials: "
                f"{list(MATERIALS.keys())}"
            )

        validated_selections.append(
            {
                "region_name": region_name,
                "material_name": material_name,
            }
        )

    return validated_selections


# ============================================================
# LangGraph Node
# ============================================================

def material_selector_node(
    state: dict[str, Any],
) -> dict[str, Any]:

    selections = state.get(
        "material_selections",
        [],
    )

    validated_selections = validate_material_selections(
        detected_regions=state["detected_regions"],
        material_selections=selections,
    )

    return {
        "material_selections": validated_selections
    }