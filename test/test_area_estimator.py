from nodes.area_estimator import estimate_region_areas


detected_regions = [
    {
        "region_name": "main_wall",
        "short_description": "Main exterior wall",
        "approximate_coverage_percentage": 40,
    },
    {
        "region_name": "windows",
        "short_description": "Visible windows",
        "approximate_coverage_percentage": 10,
    },
    {
        "region_name": "balcony",
        "short_description": "Upper floor balcony",
        "approximate_coverage_percentage": 10,
    },
]


areas = estimate_region_areas(
    detected_regions,
    facade_area_sqft=1000,
)


print("===== AREA ESTIMATES =====")

for region, area in areas.items():
    print(f"{region}: {area} sqft")