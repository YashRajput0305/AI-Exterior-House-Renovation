from pathlib import Path

from graph.renovation_graph import build_renovation_graph


# ============================================================
# Configuration
# ============================================================

IMAGE_PATH = Path("test_house.png")

FACADE_AREA_SQFT = 1000


# ============================================================
# Load Image
# ============================================================

image_bytes = IMAGE_PATH.read_bytes()


# ============================================================
# Build Graph
# ============================================================

graph = build_renovation_graph()


# ============================================================
# Initial State
# ============================================================

initial_state = {
    "image_bytes": image_bytes,
    "image_type": "image/jpeg",
    "image_path": str(IMAGE_PATH),

    "facade_area_sqft": FACADE_AREA_SQFT,

    "material_selections": [
        {
            "region_name": "main_wall",
            "material_name": "Exterior Paint",
        },
        {
            "region_name": "balcony",
            "material_name": "Vitrified Tiles",
        },
    ],
}


# ============================================================
# Run Graph
# ============================================================

print("\n======================================")
print("       STARTING RENOVATION GRAPH")
print("======================================\n")


result = graph.invoke(initial_state)


# ============================================================
# Display Results
# ============================================================

print("\n======================================")
print("       GRAPH EXECUTION COMPLETE")
print("======================================\n")


print("===== DETECTED REGIONS =====")

for region in result.get("detected_regions", []):
    print(region)


print("\n===== AREA ESTIMATES =====")

for region, area in result.get(
    "area_estimates",
    {}
).items():

    print(
        f"{region}: {area} sqft"
    )


print("\n===== MATERIAL REQUIREMENTS =====")

for requirement in result.get(
    "material_requirements",
    []
):

    print(
        f"{requirement['region_name']} -> "
        f"{requirement['material_name']} -> "
        f"{requirement['quantity']}"
    )


print("\n===== COST BREAKDOWN =====")

cost_result = result.get(
    "cost_result",
    {}
)


for item in cost_result.get(
    "breakdown",
    []
):

    print(
        f"\nMaterial: "
        f"{item['material_name']}"
    )

    print(
        f"Quantity: "
        f"{item['quantity']} "
        f"{item['unit']}"
    )

    print(
        f"Material Cost: "
        f"₹{item['material_cost']}"
    )

    print(
        f"Labor Cost: "
        f"₹{item['labor_cost']}"
    )

    print(
        f"Total: "
        f"₹{item['total_cost']}"
    )


print("\n===== TOTAL =====")

print(
    f"Material Cost: "
    f"₹{cost_result.get('total_material_cost', 0)}"
)

print(
    f"Labor Cost: "
    f"₹{cost_result.get('total_labor_cost', 0)}"
)

print(
    f"Grand Total: "
    f"₹{cost_result.get('total_cost', 0)}"
)


print("\n===== REPORT =====")

print(
    f"PDF: "
    f"{result.get('report_path')}"
)


print("\n======================================")
print("              DONE")
print("======================================\n")