MATERIALS = {

    # =========================================================
    # WALLS
    # =========================================================

    "Exterior Paint": {
        "applied_to": ["main_wall", "secondary_wall", "pillars", "roof_edge"],
        "unit": "Litre",
        "coverage": 80,          # sqft per litre
        "rate": 350,             # ₹ / litre
        "labor_rate": 15,        # ₹ / sqft
    },

    "Texture Paint": {
        "applied_to": ["main_wall", "secondary_wall", "pillars"],
        "unit": "Kg",
        "coverage": 20,          # sqft per kg
        "rate": 180,             # ₹ / kg
        "labor_rate": 25,        # ₹ / sqft
    },

    "Stone Cladding": {
        "applied_to": ["main_wall", "secondary_wall", "pillars", "roof_edge"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 120,             # ₹ / sqft
        "labor_rate": 40,        # ₹ / sqft
    },

    "ACP Panel": {
        "applied_to": ["main_wall", "secondary_wall", "roof_edge"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 220,             # ₹ / sqft
        "labor_rate": 50,        # ₹ / sqft
    },


    # =========================================================
    # WINDOWS
    # =========================================================

    "Aluminium Windows": {
        "applied_to": ["windows"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 450,             # ₹ / sqft
        "labor_rate": 100,       # ₹ / sqft
    },

    "uPVC Windows": {
        "applied_to": ["windows"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 550,             # ₹ / sqft
        "labor_rate": 120,       # ₹ / sqft
    },

    "Wooden Windows": {
        "applied_to": ["windows"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 900,             # ₹ / sqft
        "labor_rate": 180,       # ₹ / sqft
    },


    # =========================================================
    # DOORS
    # =========================================================

    "Wooden Door": {
        "applied_to": ["doors"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 1800,            # ₹ / sqft
        "labor_rate": 250,       # ₹ / sqft
    },

    "Steel Door": {
        "applied_to": ["doors"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 1200,            # ₹ / sqft
        "labor_rate": 180,       # ₹ / sqft
    },

    "Aluminium Door": {
        "applied_to": ["doors"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 900,             # ₹ / sqft
        "labor_rate": 150,       # ₹ / sqft
    },


    # =========================================================
    # BALCONY
    # =========================================================

    "Ceramic Tiles": {
        "applied_to": ["balcony"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 80,              # ₹ / sqft
        "labor_rate": 30,        # ₹ / sqft
    },

    "Vitrified Tiles": {
        "applied_to": ["balcony"],
        "unit": "sqft",
        "coverage": 1,
        "rate": 150,             # ₹ / sqft
        "labor_rate": 35,        # ₹ / sqft
    },


    # =========================================================
    # RAILINGS
    # =========================================================

    "MS Railing": {
        "applied_to": ["railings"],
        "unit": "rft",
        "coverage": None,
        "rate": 450,             # ₹ / running ft
        "labor_rate": 80,        # ₹ / running ft
    },

    "Glass Railing": {
        "applied_to": ["railings"],
        "unit": "rft",
        "coverage": None,
        "rate": 1200,            # ₹ / running ft
        "labor_rate": 150,       # ₹ / running ft
    },
}


# =============================================================
# MATERIAL OPTIONS PER DETECTED REGION
# =============================================================

MATERIAL_OPTIONS = {

    "main_wall": [
        "NA",
        "Exterior Paint",
        "Texture Paint",
        "Stone Cladding",
        "ACP Panel",
    ],

    "secondary_wall": [
        "NA",
        "Exterior Paint",
        "Texture Paint",
        "Stone Cladding",
        "ACP Panel",
    ],

    "windows": [
        "NA",
        "Aluminium Windows",
        "uPVC Windows",
        "Wooden Windows",
    ],

    "doors": [
        "NA",
        "Wooden Door",
        "Steel Door",
        "Aluminium Door",
    ],

    "balcony": [
        "NA",
        "Ceramic Tiles",
        "Vitrified Tiles",
    ],

    "railings": [
        "NA",
        "MS Railing",
        "Glass Railing",
    ],

    "pillars": [
        "NA",
        "Exterior Paint",
        "Texture Paint",
        "Stone Cladding",
    ],

    "roof_edge": [
        "NA",
        "Exterior Paint",
        "Stone Cladding",
        "ACP Panel",
    ],
}