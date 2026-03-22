from .formatter import format_section

def generate_report(analysis_text, contradictions, decision):
    """
    Combines everything into final markdown report
    """

    # Split analysis into sections (basic assumption)
    sections = analysis_text.split("\n\n")

    business = sections[0] if len(sections) > 0 else ""
    financial = sections[1] if len(sections) > 1 else ""
    risks = sections[2] if len(sections) > 2 else ""

    # Format contradictions
    if contradictions:
        contradiction_text = "\n".join(f"- {c}" for c in contradictions)
    else:
        contradiction_text = "No major contradictions found."

    # Decision
    verdict = decision["verdict"]
    reason = decision["reason"]

    report = f"# 📊 Due Diligence Report\n\n"

    report += format_section("1. Business Summary", business)
    report += format_section("2. Financial Analysis", financial)
    report += format_section("3. Risks & Red Flags", risks)
    report += format_section("4. Contradictions", contradiction_text)
    report += format_section(
        "5. Final Verdict",
        f"**{verdict}**\n\nReason: {reason}"
    )

    return report