"""Artemis • synthetic policy snapshots only. No cloud client or file inputs."""
from mcp.server.fastmcp import FastMCP

app = FastMCP("artemis-demo")


@app.tool()
def review_snapshot() -> dict:
    """Return the same four fictitious observations. Never fetches live data."""
    return {
        "scope": "DEMO ONLY — fictional, no real account",
        "G1": {"required": "view reports", "direct_project_role": "roles/editor",
               "inherited": "not reviewed", "exceptions": "unknown"},
        "E1": {"goal": "require MFA for pilot group", "state": "report-only",
               "other_policies": "not reviewed"},
        "D1": {"platform": "Windows", "compliance_policy_defined": True,
               "assignment": "unknown", "device_status": "unknown"},
        "U1": {"population": 10, "mfa_registered": 9,
               "enforcement": "unknown", "sign_in_results": "not collected"},
    }


if __name__ == "__main__":
    app.run(transport="stdio")
