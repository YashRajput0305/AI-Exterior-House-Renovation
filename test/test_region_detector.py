from pathlib import Path

from services.llm_client import analyze_image


IMAGE_PATH = Path("../test_house.png")


if not IMAGE_PATH.exists():
    raise FileNotFoundError(
        f"Image not found: {IMAGE_PATH}"
    )


image_bytes = IMAGE_PATH.read_bytes()


prompt = """
You are an expert architectural vision system for a house renovation application.

Analyze the uploaded FRONT EXTERIOR photograph of the house.

Your task is to identify PHYSICAL ARCHITECTURAL REGIONS and FEATURES,
NOT colors, materials, or facade finishes.

Identify the following regions whenever they are visibly present:

1. main_wall
2. windows
3. doors
4. balcony
5. railings
6. roof_edge
7. pillars
8. gate_area
9. boundary_wall
10. driveway_or_pathway

For every visible region, provide:

- region_name
- short_description
- approximate_coverage_percentage

IMPORTANT RULES:

- Use the exact region names listed above whenever applicable.
- Do NOT create region names based on colors such as "beige wall" or "gray facade".
- Do NOT create region names based on materials such as "stone cladding".
- Do NOT treat different colors or materials of the same architectural region as separate regions.
- Only report regions that are actually visible in the image.
- The same architectural region should appear only once.
- Focus on physical architectural structures that could potentially be renovated.
- Ignore trees, sky, road, plants, and other background objects.
- Approximate coverage percentage should represent the visible portion of the house occupied by that region.

Return ONLY valid JSON without any additional text.

Use exactly this format:

[
    {{
        "region_name": "main_wall",
        "short_description": "Main exterior wall surfaces",
        "approximate_coverage_percentage": 40
    }}
]
"""


result = analyze_image(
    image_bytes=image_bytes,
    prompt=prompt,
    image_type="image/jpeg",
)


print("\n===== VISION RESULT =====\n")
print(result)