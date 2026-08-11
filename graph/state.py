from typing import Any, TypedDict


class RenovationState(TypedDict, total=False):

    # --------------------------------------------------
    # Input
    # --------------------------------------------------

    image_bytes: bytes
    image_type: str
    image_path: str

    # Total facade area supplied by the user.
    facade_area_sqft: float

    # --------------------------------------------------
    # Vision
    # --------------------------------------------------

    detected_regions: list[dict[str, Any]]

    # --------------------------------------------------
    # Area estimation
    # --------------------------------------------------

    area_estimates: dict[str, float]

    # --------------------------------------------------
    # Material selection
    # --------------------------------------------------

    material_selections: list[dict[str, Any]]

    # Example:
    #
    # [
    #     {
    #         "region_name": "main_wall",
    #         "material_name": "Exterior Paint"
    #     }
    # ]

    material_requirements: list[dict[str, Any]]

    # --------------------------------------------------
    # Cost
    # --------------------------------------------------

    cost_result: dict[str, Any]

    # --------------------------------------------------
    # Report
    # --------------------------------------------------

    report_path: str