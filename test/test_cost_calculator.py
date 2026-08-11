from nodes.cost_calculator import calculate_total_cost


material_requirements = [
    {
        "material_name": "Exterior Paint",
        "quantity": 5.5,
    },
    {
        "material_name": "Stone Cladding",
        "quantity": 100,
    },
    {
        "material_name": "Glass Railing",
        "quantity": 20,
    },
]


result = calculate_total_cost(
    material_requirements
)


print("\n===== COST BREAKDOWN =====\n")


for item in result["breakdown"]:
    print(
        f"{item['material_name']}: "
        f"{item['quantity']} {item['unit']}"
    )

    print(
        f"  Material Cost: "
        f"₹{item['material_cost']}"
    )

    print(
        f"  Labor Cost: "
        f"₹{item['labor_cost']}"
    )

    print(
        f"  Total: "
        f"₹{item['total_cost']}"
    )

    print()


print("==========================")
print(
    f"Total Material Cost: "
    f"₹{result['total_material_cost']}"
)
print(
    f"Total Labor Cost: "
    f"₹{result['total_labor_cost']}"
)
print(
    f"Grand Total: "
    f"₹{result['total_cost']}"
)