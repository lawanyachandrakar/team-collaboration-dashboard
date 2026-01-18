# =====================================================
# Team Collaboration Efficiency Dashboard
# AI-Based Simulation (Quantum Entanglement–Inspired Analogy)
# =====================================================

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Team Collaboration Efficiency Dashboard",
    layout="centered"
)

st.title("Team Collaboration Efficiency Dashboard")
st.subheader("AI-Based Simulation (Quantum Entanglement–Inspired Analogy)")

st.markdown(
    """
    This dashboard serves as a managerial decision-support tool.
    It allows users to explore how different levels of collaboration
    affect team efficiency using an AI-based simulation.
    """
)

# -----------------------------
# Sidebar Controls
# -----------------------------
st.sidebar.header("Simulation Controls")

collaboration_level = st.sidebar.slider(
    "Collaboration Level (Entanglement)",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05
)

task_complexity = st.sidebar.slider(
    "Task Complexity",
    min_value=0.0,
    max_value=1.0,
    value=0.6,
    step=0.05
)

simulation_runs = st.sidebar.number_input(
    "Number of Simulation Runs",
    min_value=10,
    max_value=500,
    value=50,
    step=10
)

BASE_PRODUCTIVITY = 100

# -----------------------------
# Simulation Function
# -----------------------------
def run_simulation(entanglement, task_complexity):
    coordination_gain = entanglement * (1 - task_complexity)
    overload_penalty = (entanglement ** 2) * task_complexity
    noise = np.random.normal(0, 0.05)

    efficiency = (
        BASE_PRODUCTIVITY
        * (1 + coordination_gain - overload_penalty + noise)
    )

    return max(efficiency, 0)

# -----------------------------
# Run Simulation
# -----------------------------
efficiency_scores = []

for _ in range(simulation_runs):
    efficiency_scores.append(
        run_simulation(collaboration_level, task_complexity)
    )

average_efficiency = np.mean(efficiency_scores)
std_deviation = np.std(efficiency_scores)

# -----------------------------
# Display Key Metrics
# -----------------------------
st.markdown("### Simulation Results")

col1, col2 = st.columns(2)
col1.metric("Average Team Efficiency", f"{average_efficiency:.2f}")
col2.metric("Standard Deviation", f"{std_deviation:.2f}")

# -----------------------------
# Generate Inverted U-Curve
# -----------------------------
st.markdown("### Effect of Collaboration on Team Efficiency")

collaboration_range = np.linspace(0, 1, 20)
average_results = []

for c in collaboration_range:
    run_values = []
    for _ in range(30):
        run_values.append(run_simulation(c, task_complexity))
    average_results.append(np.mean(run_values))

fig, ax = plt.subplots()
ax.plot(collaboration_range, average_results, marker="o")
ax.axvline(collaboration_level, linestyle="--")

ax.set_xlabel("Collaboration Level (Entanglement)")
ax.set_ylabel("Average Efficiency")
ax.set_title("Inverted U-Shaped Relationship Between Collaboration and Efficiency")

st.pyplot(fig)

# -----------------------------
# Interpretation Section
# -----------------------------
st.markdown("### Interpretation")

st.info(
    """
    - Low collaboration results in poor coordination and weak performance.
    - Moderate collaboration produces the highest team efficiency.
    - Excessive collaboration leads to communication overload and dependency.

    These results support the project's central finding that increased collaboration
    does not always lead to improved performance.
    """
)
