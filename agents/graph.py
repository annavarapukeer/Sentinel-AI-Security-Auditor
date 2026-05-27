from langgraph.graph import StateGraph, END
from agents.state import SentinelState
from agents.nodes import execution_node, cia_mapping_node

workflow = StateGraph(SentinelState)

workflow.add_node("execute_scan", execution_node)
workflow.add_node("analyze_and_map", cia_mapping_node)

workflow.set_entry_point("execute_scan")
workflow.add_edge("execute_scan", "analyze_and_map")
workflow.add_edge("analyze_and_map", END)

sentinel_agent = workflow.compile()