from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
)


def generate_report(
    output_path: str,
    area_estimates: dict[str, float],
    cost_result: dict[str, Any],
    material_selections: list[dict[str, Any]],
    original_image_path: str | None = None,
) -> str:
    """
    Generate the renovation estimate PDF.

    Returns:
        Path to the generated PDF.
    """

    output = Path(output_path)

    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()

    story = []

    # --------------------------------------------------
    # Title
    # --------------------------------------------------

    story.append(
        Paragraph(
            "AI House Renovation Report",
            styles["Title"],
        )
    )

    story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Original Image
    # --------------------------------------------------

    if original_image_path:
        image_path = Path(original_image_path)

        if image_path.exists():
            image = Image(
                str(image_path),
                width=5.5 * inch,
                height=4 * inch,
            )

            story.append(image)
            story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Material Selections
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Renovation Selections",
            styles["Heading2"],
        )
    )

    selection_data = [
        ["Region", "Material"]
    ]

    for selection in material_selections:
        selection_data.append(
            [
                selection.get("region_name", ""),
                selection.get("material_name", ""),
            ]
        )

    selection_table = Table(
        selection_data,
        repeatRows=1,
    )

    selection_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey,
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey,
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),
            ]
        )
    )

    story.append(selection_table)
    story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Area Estimates
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Area Estimates",
            styles["Heading2"],
        )
    )

    area_data = [
        ["Region", "Estimated Area (sqft)"]
    ]

    for region, area in area_estimates.items():
        area_data.append(
            [
                region,
                f"{area:.2f}",
            ]
        )

    area_table = Table(
        area_data,
        repeatRows=1,
    )

    area_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey,
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey,
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    6,
                ),
            ]
        )
    )

    story.append(area_table)
    story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Cost Breakdown
    # --------------------------------------------------

    story.append(
        Paragraph(
            "Cost Breakdown",
            styles["Heading2"],
        )
    )

    cost_data = [
        [
            "Material",
            "Quantity",
            "Unit",
            "Material Cost",
            "Labor Cost",
            "Total",
        ]
    ]

    for item in cost_result["breakdown"]:
        cost_data.append(
            [
                item["material_name"],
                f"{item['quantity']:.2f}",
                item["unit"],
                f"₹{item['material_cost']:.2f}",
                f"₹{item['labor_cost']:.2f}",
                f"₹{item['total_cost']:.2f}",
            ]
        )

    cost_table = Table(
        cost_data,
        repeatRows=1,
    )

    cost_table.setStyle(
        TableStyle(
            [
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey,
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey,
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    5,
                ),
                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    8,
                ),
            ]
        )
    )

    story.append(cost_table)
    story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Total
    # --------------------------------------------------

    story.append(
        Paragraph(
            f"<b>Total Material Cost:</b> "
            f"₹{cost_result['total_material_cost']:.2f}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Total Labor Cost:</b> "
            f"₹{cost_result['total_labor_cost']:.2f}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Total Estimated Cost:</b> "
            f"₹{cost_result['total_cost']:.2f}",
            styles["Heading2"],
        )
    )

    story.append(Spacer(1, 20))

    # --------------------------------------------------
    # Disclaimer
    # --------------------------------------------------

    story.append(
        Paragraph(
            "<b>Disclaimer:</b> "
            "This report provides an AI-assisted preliminary "
            "renovation estimate. Actual quantities, material "
            "requirements, labor costs, and final project costs "
            "may vary based on site measurements, material "
            "selection, contractor rates, and actual site "
            "conditions.",
            styles["Normal"],
        )
    )

    doc.build(story)

    return str(output)

def report_generator_node(
    state: dict[str, Any],
) -> dict[str, Any]:

    report_path = generate_report(
        output_path="renovation_report.pdf",

        area_estimates=state[
            "area_estimates"
        ],

        cost_result=state[
            "cost_result"
        ],

        material_selections=state.get(
            "material_selections",
            [],
        ),

        original_image_path=state.get(
            "image_path"
        ),
    )

    return {
        "report_path": report_path
    }