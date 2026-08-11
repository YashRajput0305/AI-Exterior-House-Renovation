import streamlit as st
from pathlib import Path

from graph.renovation_graph import (
    build_renovation_graph,
    build_estimation_graph,
)
from nodes.region_detector import detect_regions
from nodes.area_estimator import estimate_region_areas
from config.materials import MATERIALS, MATERIAL_OPTIONS


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI House Renovator",
    page_icon="🏠",
    layout="wide",
)


# ============================================================
# TITLE
# ============================================================

st.title("🏠 AI House Renovator")

st.write(
    "Upload a house image, detect renovation regions, "
    "select materials, and calculate the estimated cost."
)


# ============================================================
# SESSION STATE
# ============================================================

if "detected_regions" not in st.session_state:
    st.session_state.detected_regions = None

if "area_estimates" not in st.session_state:
    st.session_state.area_estimates = None

if "uploaded_image_bytes" not in st.session_state:
    st.session_state.uploaded_image_bytes = None

if "uploaded_image_type" not in st.session_state:
    st.session_state.uploaded_image_type = None


# ============================================================
# IMAGE UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload House Exterior Image",
    type=["jpg", "jpeg", "png"],
)


# ============================================================
# FACADE AREA INPUT
# ============================================================

facade_area_sqft = st.number_input(
    "Total Facade Area (sqft)",
    min_value=100.0,
    value=1100.0,
    step=50.0,
)


# ============================================================
# ANALYZE IMAGE
# ============================================================

if uploaded_file:

    st.image(
        uploaded_file,
        caption="Uploaded House Image",
        width="stretch",
    )

    if st.button("🔍 Analyze House"):

        image_bytes = uploaded_file.getvalue()

        image_type = uploaded_file.type

        with st.spinner("Analyzing house image..."):

            detected_regions = detect_regions(
                image_bytes=image_bytes,
                image_type=image_type,
            )

            area_estimates = estimate_region_areas(
                detected_regions=detected_regions,
                facade_area_sqft=facade_area_sqft,
            )

        # Save results
        st.session_state.detected_regions = detected_regions
        st.session_state.area_estimates = area_estimates
        st.session_state.uploaded_image_bytes = image_bytes
        st.session_state.uploaded_image_type = image_type

        st.success("House analysis completed!")


# ============================================================
# SHOW DETECTED REGIONS
# ============================================================

if st.session_state.detected_regions:

    st.divider()

    st.subheader("Detected Renovation Regions")

    for region in st.session_state.detected_regions:

        region_name = region["region_name"]

        region_type = region["region_type"]

        description = region["short_description"]

        coverage = region[
            "approximate_coverage_percentage"
        ]

        if region_type == "facade":

            area = st.session_state.area_estimates.get(
                region_name,
                0,
            )

            st.write(
                f"**{region_name.replace('_', ' ').title()}**"
            )

            st.caption(description)

            st.write(
                f"Coverage: {coverage}% | "
                f"Estimated Area: {area} sqft"
            )

        else:

            st.write(
                f"**{region_name.replace('_', ' ').title()}**"
            )

            st.caption(description)

            st.write(
                "Property region — not included "
                "in facade area calculation."
            )


# ============================================================
# MATERIAL SELECTION
# ============================================================

if st.session_state.detected_regions:

    st.divider()

    st.subheader("Select Renovation Materials")

    material_selections = []

    # material_names = list(MATERIALS.keys())

    facade_regions = [
        region
        for region in st.session_state.detected_regions
        if region.get("region_type") == "facade"
    ]

    for region in facade_regions:

        region_name = region["region_name"]

        material_options = MATERIAL_OPTIONS.get(
            region_name,
            []
        )

        area = st.session_state.area_estimates.get(
            region_name,
            0,
        )

        col1, col2 = st.columns([1, 2])

        with col1:

            st.write(
                f"**{region_name.replace('_', ' ').title()}**"
            )

            st.caption(
                f"Estimated area: {area} sqft"
            )

        with col2:

            selected_material = st.selectbox(
                "Material",
                options=material_options,
                key=f"material_{region_name}",
            )

        material_selections.append(
            {
                "region_name": region_name,
                "material_name": selected_material,
            }
        )


# ============================================================
# GENERATE RENOVATION ESTIMATE
# ============================================================

if st.session_state.detected_regions:

    st.divider()

    if st.button(
            "💰 Generate Renovation Estimate",
            type="primary",
    ):

        with st.spinner(
                "Calculating renovation cost..."
        ):

            graph = build_estimation_graph()

            initial_state = {
                "image_bytes": (
                    st.session_state.uploaded_image_bytes
                ),

                "image_type": (
                    st.session_state.uploaded_image_type
                ),

                "facade_area_sqft": facade_area_sqft,

                # Reuse already detected regions
                "detected_regions": (
                    st.session_state.detected_regions
                ),

                # Reuse already calculated areas
                "area_estimates": (
                    st.session_state.area_estimates
                ),

                # User's current material selections
                "material_selections": material_selections,
            }

            # IMPORTANT:
            # Start the graph from material_selector,
            # NOT from region_detector.

            result = graph.invoke(
                {
                    "detected_regions": st.session_state.detected_regions,
                    "area_estimates": st.session_state.area_estimates,
                    "facade_area_sqft": facade_area_sqft,
                    "material_selections": material_selections,
                    "image_bytes": st.session_state.uploaded_image_bytes,
                    "image_type": st.session_state.uploaded_image_type,
                }
            )

            report_path = result.get("report_path")

            if report_path and Path(report_path).exists():
                st.divider()

                st.subheader("Renovation Report")

                with open(report_path, "rb") as pdf_file:
                    st.download_button(
                        label="📄 Download PDF Report",
                        data=pdf_file,
                        file_name="renovation_report.pdf",
                        mime="application/pdf",
                    )

        st.success(
            "Renovation estimate generated successfully!"
        )

        # ====================================================
        # DISPLAY COST RESULTS
        # ====================================================

        st.divider()

        st.subheader("Cost Estimate")

        cost_result = result.get(
            "cost_result",
            {},
        )

        for item in cost_result.get(
            "breakdown",
            [],
        ):

            with st.expander(
                item["material_name"],
                expanded=True,
            ):

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Quantity",
                    f"{item['quantity']} "
                    f"{item['unit']}",
                )

                col2.metric(
                    "Material Cost",
                    f"₹{item['material_cost']:,.2f}",
                )

                col3.metric(
                    "Total Cost",
                    f"₹{item['total_cost']:,.2f}",
                )

                st.write(
                    f"Labor Cost: "
                    f"₹{item['labor_cost']:,.2f}"
                )

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Material Cost",
            f"₹{cost_result.get('total_material_cost', 0):,.2f}",
        )

        col2.metric(
            "Total Labor Cost",
            f"₹{cost_result.get('total_labor_cost', 0):,.2f}",
        )

        col3.metric(
            "Grand Total",
            f"₹{cost_result.get('total_cost', 0):,.2f}",
        )