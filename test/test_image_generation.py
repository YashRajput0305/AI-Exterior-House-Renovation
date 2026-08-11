from services.image_client import generate_renovated_image


prompt = """
Renovate this house exterior according to the following instructions.

Change only the main exterior wall surfaces to a modern
light gray exterior paint.

Keep all other architectural elements unchanged:

- windows
- doors
- balcony
- railings
- pillars
- roof
- gate
- boundary wall
- driveway

Preserve the original:

- architecture
- proportions
- geometry
- camera angle
- perspective
- lighting
- surroundings

Do not add new architectural elements.

Do not remove existing architectural elements.

The result should look like a realistic photograph
of the same house after renovation.
"""


output = generate_renovated_image(
    image_path="test_house.png",
    prompt=prompt,
    output_path="renovated_house.png",
)

print("======================================")
print("IMAGE GENERATION COMPLETE")
print("======================================")
print(f"Output: {output}")