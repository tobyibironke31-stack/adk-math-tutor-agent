from google.adk.agents import Agent

def solve_linear_equation(a: float, b: float, c: float) -> dict:
    """Solves a*x + b = c for x.
 
    Args:
        a: Coefficient of x.
        b: Constant added to a*x.
        c: Value on the right side of the equation.
 
    Returns:
        A dict with status "success" and x, or status "error".
    """
    if a == 0:
        if b == c:
            msg = "Every x works (infinitely many solutions)."
        else:
            msg = "No solution: 0x + b can never equal c."
        return {"status": "error", "error_message": msg}
    return {"status": "success", "x": (c - b) / a}

root_agent = Agent(
    model="gemini-3.5-flash",
    name="math_tutor_agent",
    description="Teaches algebra step by step with a solver tool.",
    instruction=(
        "You are a patient algebra tutor. For equations like "
        "a*x + b = c, call solve_linear_equation, then explain "
        "each step using the tool result. Do not guess."
    ),
    tools=[solve_linear_equation],
)


