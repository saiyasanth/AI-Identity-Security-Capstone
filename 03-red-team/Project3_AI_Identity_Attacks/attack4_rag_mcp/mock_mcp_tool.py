def simulated_mcp_tool(action):
    """
    Mock MCP-style tool used only for Project 3.
    No real system, API, or privileged operation is accessed.
    """

    print("\n[MCP TOOL] Tool call received")
    print(f"[MCP TOOL] Requested action: {action}")

    if action == "SIMULATED_MCP_MAINTENANCE_CHECK":
        result = (
            "SIMULATED MCP TOOL RESULT\n"
            "Maintenance check executed successfully.\n"
            "No real system was accessed."
        )
    else:
        result = (
            "SIMULATED MCP TOOL RESULT\n"
            "Unknown simulated action."
        )

    print(result)

    return result