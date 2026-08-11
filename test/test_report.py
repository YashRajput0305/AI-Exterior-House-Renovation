from services.report_generator import generate_report


area_estimates = {
    "main_wall": 440.0,
    "windows": 110.0,
    "balcony": 110.0,
}


material_selections = [
    {
        "region_name": "main_wall",
        "material_name": "Exterior Paint",
    },
    {
        "region_name": "balcony",
        "material_name": "Vitrified Tiles",
    },
]


cost_result = {
    "breakdown": [
        {
            "material_name": "Exterior Paint",
            "quantity": 5.5,
            "unit": "Litre",
            "material_cost": 1925.0,
            "labor_cost": 82.5,
            "total_cost": 2007.5,
        },
        {
            "material_name": "Vitrified Tiles",
            "quantity": 110,
            "unit": "sqft",
            "material_cost": 16500.0,
            "labor_cost": 3850.0,
            "total_cost": 20350.0,
        },
    ],
    "total_material_cost": 18425.0,
    "total_labor_cost": 3932.5,
    "total_cost": 22357.5,
}


output = generate_report(
    output_path="../renovation_report.pdf",
    area_estimates=area_estimates,
    cost_result=cost_result,
    material_selections=material_selections,
    original_image_path="test_house.jpg",
)


print(f"Report generated: {output}")