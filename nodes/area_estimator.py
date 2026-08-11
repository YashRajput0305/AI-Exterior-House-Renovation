from typing import Any, Dict

from config.constants import (
    DEFAULT_FACADE_AREA_SQFT,
    WASTAGE_MULTIPLIER,
)


def estimate_region_areas(
    detected_regions: list[dict],
    facade_area_sqft: float = DEFAULT_FACADE_AREA_SQFT,
) -> Dict[str, float]:

    if facade_area_sqft <= 0:
        raise ValueError(
            "Facade area must be greater than zero."
        )

    area_estimates = {}

    for region in detected_regions:

        if region.get("region_type") != "facade":
            continue

        region_name = region.get("region_name")

        coverage = region.get(
            "approximate_coverage_percentage",
            region.get("coverage_percent", 0),
        )

        if not region_name:
            continue

        try:
            coverage = float(coverage)
        except (TypeError, ValueError):
            coverage = 0

        base_area = (
            facade_area_sqft *
            coverage /
            100
        )

        estimated_area = (
            base_area *
            WASTAGE_MULTIPLIER
        )

        area_estimates[region_name] = round(
            estimated_area,
            2,
        )

    return area_estimates


# =====================================================
# LangGraph Node
# =====================================================

def area_estimator_node(
    state: dict[str, Any],
) -> dict[str, Any]:

    area_estimates = estimate_region_areas(
        detected_regions=state["detected_regions"],
        facade_area_sqft=state.get(
            "facade_area_sqft",
            DEFAULT_FACADE_AREA_SQFT,
        ),
    )

    return {
        "area_estimates": area_estimates
    }