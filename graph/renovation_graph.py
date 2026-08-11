from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from graph.state import RenovationState

from nodes.region_detector import (
    region_detector_node,
)

from nodes.area_estimator import (
    area_estimator_node,
)

from nodes.material_requirement import (
    material_requirement_node,
)

from nodes.cost_calculator import (
    cost_calculator_node,
)

from nodes.report_generator import (
    report_generator_node,
)

from nodes.material_selector import (
    material_selector_node,
)


def build_renovation_graph():

    graph = StateGraph(
        RenovationState
    )

    # ---------------------------------------------
    # Nodes
    # ---------------------------------------------

    graph.add_node(
        "region_detector",
        region_detector_node,
    )

    graph.add_node(
        "area_estimator",
        area_estimator_node,
    )

    graph.add_node(
        "material_requirement",
        material_requirement_node,
    )

    graph.add_node(
        "cost_calculator",
        cost_calculator_node,
    )

    graph.add_node(
        "report_generator",
        report_generator_node,
    )

    graph.add_node(
        "material_selector",
        material_selector_node,
    )

    # ---------------------------------------------
    # Flow
    # ---------------------------------------------

    graph.add_edge(
        START,
        "region_detector",
    )

    graph.add_edge(
        "region_detector",
        "area_estimator",
    )

    graph.add_edge(
        "area_estimator",
        "material_selector",
    )

    graph.add_edge(
        "material_selector",
        "material_requirement",
    )

    graph.add_edge(
        "material_requirement",
        "cost_calculator",
    )

    graph.add_edge(
        "cost_calculator",
        "report_generator",
    )

    graph.add_edge(
        "report_generator",
        END,
    )

    return graph.compile()


def build_estimation_graph():
    graph = StateGraph(RenovationState)

    graph.add_node(
        "material_selector",
        material_selector_node,
    )

    graph.add_node(
        "material_requirement",
        material_requirement_node,
    )

    graph.add_node(
        "cost_calculator",
        cost_calculator_node,
    )

    graph.add_node(
        "report_generator",
        report_generator_node,
    )

    graph.set_entry_point(
        "material_selector"
    )

    graph.add_edge(
        "material_selector",
        "material_requirement",
    )

    graph.add_edge(
        "material_requirement",
        "cost_calculator",
    )

    graph.add_edge(
        "cost_calculator",
        "report_generator",
    )

    graph.add_edge(
        "report_generator",
        END,
    )

    return graph.compile()