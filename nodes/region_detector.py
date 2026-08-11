import json
import re
from typing import Any

from services.llm_client import analyze_image


REGION_DETECTION_PROMPT = """
You are an expert architectural vision system for an AI-powered
house renovation application.

Your task is to analyze the uploaded front exterior photograph of
a house and identify the visible architectural regions that are
relevant to renovation.

============================================================
PRIMARY OBJECTIVE
============================================================

Identify the physical architectural regions visible in the image.

The output will be used by a downstream system to:

1. Estimate the area of each facade region.
2. Select renovation materials.
3. Calculate material quantities.
4. Estimate renovation costs.

Therefore, region classification and coverage percentages must be
consistent and must NOT double-count the same facade surface.

============================================================
REGION TYPES
============================================================

Every region MUST belong to exactly one of these categories:

FAÇADE REGIONS:
- main_wall
- secondary_wall
- windows
- doors
- balcony
- railings
- roof_edge
- pillars

PROPERTY / EXTERIOR REGIONS:
- gate_area
- boundary_wall
- driveway_or_pathway

============================================================
FAÇADE VS PROPERTY
============================================================

FAÇADE REGIONS are physically part of the house structure.

Examples:
- exterior walls
- windows
- doors
- balconies
- railings
- pillars
- roof/parapet edges

PROPERTY / EXTERIOR REGIONS are outside the main house facade.

Examples:
- compound gate
- boundary wall
- driveway
- pathway

IMPORTANT:

Only FAÇADE REGIONS participate in facade coverage percentage
calculation.

PROPERTY / EXTERIOR REGIONS must have:

"approximate_coverage_percentage": null

Do NOT estimate their percentage relative to the house facade.

============================================================
FAÇADE COVERAGE RULE
============================================================

For FAÇADE REGIONS, the coverage percentage represents the
percentage of the TOTAL VISIBLE HOUSE FACADE AREA occupied by that
region.

It does NOT represent:

- percentage of the entire photograph
- percentage of the image
- percentage of the property
- confidence
- renovation priority

The facade percentages should describe how the visible facade is
distributed between its architectural components.

IMPORTANT:

Avoid double counting.

For example, if a window occupies part of a wall:

- count the window as "windows"
- do NOT count that same window area again as "main_wall"

Similarly:

- balcony slab should not be counted as main_wall
- railing should not be counted as balcony
- door should not be counted as main_wall
- pillar should not be counted as main_wall

============================================================
COVERAGE CONSISTENCY
============================================================

For facade regions:

The total of the coverage percentages should generally be close
to 100%.

Small differences are acceptable because of:

- occlusion
- perspective
- partially visible structures
- ambiguous boundaries
- image quality

Try to keep the total between approximately 90% and 100%.

Do NOT intentionally make the total exceed 100%.

============================================================
MAIN WALL
============================================================

Use "main_wall" for the primary exterior wall surfaces.

Examples:

- painted plaster wall
- textured wall
- large facade wall
- visible upper/lower wall surfaces

Exclude clearly identifiable:

- windows
- doors
- balconies
- pillars
- railings

from the main_wall percentage.

============================================================
SECONDARY WALL
============================================================

Use "secondary_wall" only when there is a clearly separate wall
surface that is architecturally distinct from the main wall.

Examples:

- stone-clad accent wall
- recessed wall section
- separate facade wing
- clearly separate side wall

Do NOT create secondary_wall merely because the wall has a different
color.

============================================================
WINDOWS
============================================================

Use "windows" for visible window assemblies.

Include:

- glass
- frames
- window openings

Do not include the surrounding wall.

============================================================
DOORS
============================================================

Use "doors" only for clearly identifiable exterior doors.

Include:

- main entrance door
- side entrance door
- visible exterior doors

Do NOT classify windows as doors.

If a large opening contains both a door and windows and they cannot
be reliably separated, classify the visible opening according to
the dominant component rather than inventing separate regions.

============================================================
BALCONY
============================================================

Use "balcony" only when a projecting or recessed balcony structure
is clearly visible.

Include:

- balcony slab
- balcony floor
- balcony structural area

Do NOT include balcony railings in the balcony coverage.

============================================================
RAILINGS
============================================================

Use "railings" for visible balcony or terrace railing structures.

Examples:

- glass railing
- metal railing
- steel railing
- decorative railing

Do NOT include the balcony slab.

============================================================
ROOF EDGE
============================================================

Use "roof_edge" for visible:

- parapet
- fascia
- roof boundary
- roof-edge structure

Do NOT classify the entire roof as roof_edge if only the edge is
visible.

============================================================
PILLARS
============================================================

Use "pillars" for clearly identifiable vertical structural columns.

Examples:

- entrance pillars
- facade columns
- balcony support columns

Do NOT classify ordinary wall sections as pillars.

============================================================
GATE AREA
============================================================

Use "gate_area" for a visible property entrance gate.

Examples:

- vehicle gate
- pedestrian gate
- compound entrance gate

This is a PROPERTY / EXTERIOR region.

Its coverage percentage MUST be null.

============================================================
BOUNDARY WALL
============================================================

Use "boundary_wall" for walls surrounding the property that are
separate from the house.

This is a PROPERTY / EXTERIOR region.

Its coverage percentage MUST be null.

============================================================
DRIVEWAY / PATHWAY
============================================================

Use "driveway_or_pathway" for visible:

- driveway
- paved entrance
- walkway
- pathway

This is a PROPERTY / EXTERIOR region.

Its coverage percentage MUST be null.

============================================================
WHAT NOT TO DETECT
============================================================

Do NOT create regions for:

- sky
- clouds
- trees
- plants
- people
- cars
- motorcycles
- neighboring houses
- shadows
- sunlight
- temporary objects
- decorative objects that are not architectural regions

============================================================
FEW-SHOT EXAMPLE 1
============================================================

Example:

A two-story house has a large painted facade, several windows,
one entrance door, a balcony with glass railing, and a flat roof
parapet. A compound gate and driveway are also visible.

Correct output:

[
  {
    "region_name": "main_wall",
    "region_type": "facade",
    "short_description": "Primary painted exterior wall surfaces",
    "approximate_coverage_percentage": 58
  },
  {
    "region_name": "windows",
    "region_type": "facade",
    "short_description": "Visible window assemblies across both floors",
    "approximate_coverage_percentage": 16
  },
  {
    "region_name": "doors",
    "region_type": "facade",
    "short_description": "Main exterior entrance door",
    "approximate_coverage_percentage": 4
  },
  {
    "region_name": "balcony",
    "region_type": "facade",
    "short_description": "Projecting upper-floor balcony structure",
    "approximate_coverage_percentage": 8
  },
  {
    "region_name": "railings",
    "region_type": "facade",
    "short_description": "Glass railing surrounding the balcony",
    "approximate_coverage_percentage": 5
  },
  {
    "region_name": "roof_edge",
    "region_type": "facade",
    "short_description": "Visible flat roof parapet and roof edge",
    "approximate_coverage_percentage": 9
  },
  {
    "region_name": "gate_area",
    "region_type": "property",
    "short_description": "Property entrance gate",
    "approximate_coverage_percentage": null
  },
  {
    "region_name": "driveway_or_pathway",
    "region_type": "property",
    "short_description": "Paved driveway in front of the house",
    "approximate_coverage_percentage": null
  }
]

Notice that:

58 + 16 + 4 + 8 + 5 + 9 = 100%

The gate and driveway are detected but do not participate in
facade coverage.

============================================================
FEW-SHOT EXAMPLE 2
============================================================

Example:

A modern house has a large white wall, a stone-clad accent wall,
multiple windows, an entrance door, two pillars, a balcony with
metal railing, and a flat roof edge.

Correct output:

[
  {
    "region_name": "main_wall",
    "region_type": "facade",
    "short_description": "Large white exterior wall surfaces",
    "approximate_coverage_percentage": 50
  },
  {
    "region_name": "secondary_wall",
    "region_type": "facade",
    "short_description": "Distinct stone-clad accent wall section",
    "approximate_coverage_percentage": 15
  },
  {
    "region_name": "windows",
    "region_type": "facade",
    "short_description": "Visible window assemblies",
    "approximate_coverage_percentage": 12
  },
  {
    "region_name": "doors",
    "region_type": "facade",
    "short_description": "Main entrance door",
    "approximate_coverage_percentage": 4
  },
  {
    "region_name": "balcony",
    "region_type": "facade",
    "short_description": "Upper-floor balcony structure",
    "approximate_coverage_percentage": 7
  },
  {
    "region_name": "railings",
    "region_type": "facade",
    "short_description": "Metal balcony railing",
    "approximate_coverage_percentage": 4
  },
  {
    "region_name": "pillars",
    "region_type": "facade",
    "short_description": "Visible structural facade pillars",
    "approximate_coverage_percentage": 4
  },
  {
    "region_name": "roof_edge",
    "region_type": "facade",
    "short_description": "Flat roof parapet and roof edge",
    "approximate_coverage_percentage": 4
  }
]

Total facade coverage = 100%.

============================================================
FINAL VALIDATION
============================================================

Before returning the answer, verify:

1. Every region is actually visible.
2. Every region has exactly one region_type.
3. region_type is either "facade" or "property".
4. Facade regions have numeric coverage percentages.
5. Property regions have null coverage percentages.
6. Facade coverage does not intentionally exceed 100%.
7. The same physical surface is not counted twice.
8. Windows and doors are not counted again as main_wall.
9. Railings are not counted again as balcony.
10. Gate, boundary wall, and driveway are not included in facade
    coverage.
11. Do not invent architectural elements.

============================================================
OUTPUT FORMAT
============================================================

Return ONLY a valid JSON array.

Do not return Markdown.

Do not use ```json.

Do not include explanations.

Do not include comments.

Do not include safety messages.

Do not include any text before or after the JSON.

Each object MUST contain exactly these four fields:

- region_name
- region_type
- short_description
- approximate_coverage_percentage

The response MUST begin with "[" and MUST end with "]".
"""


def _extract_json(response: str):
    response = response.strip()

    response = re.sub(
        r"^```(?:json)?\s*",
        "",
        response,
        flags=re.IGNORECASE,
    )

    response = re.sub(
        r"\s*```$",
        "",
        response,
    )

    return json.loads(response.strip())


def detect_regions(
    image_bytes: bytes,
    image_type: str = "image/jpeg",
):
    response = analyze_image(
        image_bytes=image_bytes,
        prompt=REGION_DETECTION_PROMPT,
        image_type=image_type,
    )

    try:
        print("This is response before fail: ", response)
        regions = _extract_json(response)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Could not parse region detector response.\n"
            f"Model response:\n{response}"
        ) from exc

    if not isinstance(regions, list):
        raise ValueError(
            "Region detector response must be a JSON list."
        )

    return regions


# =====================================================
# LangGraph Node
# =====================================================

def region_detector_node(state: dict[str, Any]) -> dict[str, Any]:

    regions = detect_regions(
        image_bytes=state["image_bytes"],
        image_type=state.get(
            "image_type",
            "image/jpeg",
        ),
    )

    return {
        "detected_regions": regions
    }