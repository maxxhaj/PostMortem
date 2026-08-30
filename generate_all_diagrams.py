import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams['font.sans-serif'] = 'Helvetica'
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 0.8

# --- Diagram 1: End-to-End System Topology ---
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.axis('off')

ax.text(5, 4.7, "PS3 BusinessIntelligence.ai — End-to-End System Topology & Governance Boundary", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

boxes = [
    ("Layer 1 & 2\nSimulator", 0.5, 3.2, "#f1f5f9", "#334155"),
    ("Stage 1\nData Reconciliation", 2.3, 3.2, "#e0f2fe", "#0369a1"),
    ("Stages 2-4\nSignificance & Decomp", 4.2, 3.2, "#e0f2fe", "#0369a1"),
    ("Stages 5a-c\nFingerprint & Confounded", 6.1, 3.2, "#fef3c7", "#b45309"),
    ("Stage 6\nEvidence Retrieval", 8.0, 3.2, "#e0f2fe", "#0369a1"),
    ("Stage 7\nHypothesis Debate", 8.0, 1.5, "#fef3c7", "#b45309"),
    ("Stage 8\nCounterfactual SCM", 6.1, 1.5, "#dcfce7", "#15803d"),
    ("Stage 9\nRecommendation", 4.2, 1.5, "#dcfce7", "#15803d"),
    ("Stage 10\nPersona Routing", 2.3, 1.5, "#f3e8ff", "#6b21a8"),
    ("Stage 11\nLLM Narration", 0.5, 1.5, "#fae8ff", "#86198f")
]

for text, x, y, bg, border in boxes:
    rect = patches.FancyBboxPatch((x-0.7, y-0.45), 1.4, 0.9, boxstyle="round,pad=0.05",
                                 facecolor=bg, edgecolor=border, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#1e293b')

arrows = [
    (1.2, 3.2, 1.6, 3.2), (3.0, 3.2, 3.5, 3.2), (4.9, 3.2, 5.4, 3.2), (6.8, 3.2, 7.3, 3.2),
    (8.0, 2.75, 8.0, 1.95), (7.3, 1.5, 6.8, 1.5), (5.4, 1.5, 4.9, 1.5), (3.5, 1.5, 3.0, 1.5),
    (1.6, 1.5, 1.2, 1.5)
]

for x1, y1, x2, y2 in arrows:
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color="#475569", lw=1.2))

rect_guard = patches.FancyBboxPatch((0.2, 0.4), 9.6, 0.6, boxstyle="round,pad=0.05",
                                    facecolor="#fff1f2", edgecolor="#be123c", linestyle="--", linewidth=1.2)
ax.add_patch(rect_guard)
ax.text(5, 0.7, "Strict Architectural Boundary: Deterministic & Trained ML Math (Stages 1-10)  |  LLM Bounded Purely to Narration (Stage 11)",
        ha='center', va='center', fontsize=7.5, fontweight='bold', color="#9f1239")

plt.tight_layout()
plt.savefig("fig_topology.png", dpi=300, bbox_inches='tight')
plt.close()

# --- Diagram 2: Data Reconciliation Pipeline ---
fig, ax = plt.subplots(figsize=(9, 4), dpi=300)
ax.set_xlim(0, 9)
ax.set_ylim(0, 4)
ax.axis('off')

ax.text(4.5, 3.7, "Stage 1 Data Reconciliation & Canonical Event Stream Pipeline", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

sources = [("Billing System\n(Daily Grain)", 0.8, 2.7), ("CRM System\n(30d Active Def)", 0.8, 1.8), ("Marketing Ads\n(Weekly Spend)", 0.8, 0.9)]
for name, x, y in sources:
    rect = patches.FancyBboxPatch((x-0.6, y-0.35), 1.2, 0.7, boxstyle="round,pad=0.04", facecolor="#e2e8f0", edgecolor="#475569")
    ax.add_patch(rect)
    ax.text(x, y, name, ha='center', va='center', fontsize=7, color='#1e293b')
    ax.annotate('', xy=(2.2, 1.8), xytext=(1.4, y), arrowprops=dict(arrowstyle="->", color="#64748b"))

# Semantic contract box
rect_sc = patches.FancyBboxPatch((2.2, 1.0), 1.6, 1.6, boxstyle="round,pad=0.05", facecolor="#fef3c7", edgecolor="#d97706")
ax.add_patch(rect_sc)
ax.text(3.0, 1.8, "KPI Semantic\nContract\n- Bias Rules\n- Definitions\n- Calendars", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#78350f')

ax.annotate('', xy=(4.4, 1.8), xytext=(3.8, 1.8), arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.2))

# Resolution Engine
rect_engine = patches.FancyBboxPatch((4.4, 1.0), 2.0, 1.6, boxstyle="round,pad=0.05", facecolor="#e0f2fe", edgecolor="#0284c7")
ax.add_patch(rect_engine)
ax.text(5.4, 1.8, "Reconciliation Engine\n- Fellegi-Sunter MDM\n- SCM Triangulation\n- Materiality Gate\n- Forecast Fill", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#0369a1')

ax.annotate('', xy=(7.0, 1.8), xytext=(6.4, 1.8), arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.2))

# Canonical Stream
rect_out = patches.FancyBboxPatch((7.0, 1.2), 1.6, 1.2, boxstyle="round,pad=0.05", facecolor="#dcfce7", edgecolor="#16a34a")
ax.add_patch(rect_out)
ax.text(7.8, 1.8, "Canonical Event\nStream\n(Uncertainty Tagged)", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#15803d')

plt.tight_layout()
plt.savefig("fig_reconciliation.png", dpi=300, bbox_inches='tight')
plt.close()

# --- Diagram 3: Confounded Cause Decomposition ---
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=300)
ax.set_xlim(0, 8)
ax.set_ylim(0, 3.8)
ax.axis('off')

ax.text(4, 3.5, "Stage 5b — Confounded Cause NNLS Basis Decomposition", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

rect1 = patches.FancyBboxPatch((0.4, 1.1), 3.3, 2.0, boxstyle="round,pad=0.08", facecolor="#fee2e2", edgecolor="#b91c1c")
ax.add_patch(rect1)
ax.text(2.05, 2.7, "Standard Industry Move (Flawed)", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#7f1d1d')
ax.text(2.05, 2.1, "Stage 5a Probabilities:\nProduct Outage: 42%\nMarketing Cut: 38%", ha='center', va='center', fontsize=7.5, color='#991b1b')
ax.text(2.05, 1.4, "Action: Force Top-1 ('Outage')\nResult: 38% driver discarded!", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#b91c1c')

rect2 = patches.FancyBboxPatch((4.3, 1.1), 3.3, 2.0, boxstyle="round,pad=0.08", facecolor="#dcfce7", edgecolor="#15803d")
ax.add_patch(rect2)
ax.text(5.95, 2.7, "Stage 5b Basis-Fit (Our Approach)", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#14532d')
ax.text(5.95, 2.1, "NNLS Deviation Share Fit:\nOutage Basis: 6.1 points (76%)\nMarketing Basis: 1.9 points (24%)", ha='center', va='center', fontsize=7.5, color='#166534')
ax.text(5.95, 1.4, "Action: Reconciles Total Deviation\nResult: Full movement explained!", ha='center', va='center', fontsize=7.5, fontweight='bold', color='#15803d')

ax.annotate('', xy=(4.2, 2.1), xytext=(3.8, 2.1), arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.5))

plt.tight_layout()
plt.savefig("fig_confounded_5b.png", dpi=300, bbox_inches='tight')
plt.close()

# --- Diagram 4: Counterfactual Structural Causal Model ---
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=300)
ax.set_xlim(0, 8)
ax.set_ylim(0, 3.8)
ax.axis('off')

ax.text(4, 3.5, "Stage 8 — Structural Causal Model (SCM) & Counterfactual Graph", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

nodes = [
    ("Marketing Spend", 1.2, 2.7), ("Traffic", 3.2, 2.7), ("Conversion", 5.2, 2.7),
    ("Product Reliability", 1.2, 1.2), ("Support Complaints", 3.2, 1.2), ("Churn Rate", 5.2, 1.2),
    ("Revenue (Target KPI)", 7.0, 1.95)
]

for name, x, y in nodes:
    bg = "#dbeafe" if "Target" not in name else "#fef08a"
    border = "#1d4ed8" if "Target" not in name else "#ca8a04"
    rect = patches.FancyBboxPatch((x-0.75, y-0.35), 1.5, 0.7, boxstyle="round,pad=0.04", facecolor=bg, edgecolor=border, linewidth=1.2)
    ax.add_patch(rect)
    ax.text(x, y, name, ha='center', va='center', fontsize=7, fontweight='bold', color='#1e293b')

scm_arrows = [
    (1.95, 2.7, 2.45, 2.7), (3.95, 2.7, 4.45, 2.7), (5.95, 2.7, 6.25, 2.1),
    (1.95, 1.2, 2.45, 1.2), (3.95, 1.2, 4.45, 1.2), (5.95, 1.2, 6.25, 1.8)
]
for x1, y1, x2, y2 in scm_arrows:
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.2))

plt.tight_layout()
plt.savefig("fig_counterfactual.png", dpi=300, bbox_inches='tight')
plt.close()

# --- Diagram 5: Phased Implementation Roadmap ---
fig, ax = plt.subplots(figsize=(9, 4), dpi=300)
ax.set_xlim(0, 9)
ax.set_ylim(0, 4)
ax.axis('off')

ax.text(4.5, 3.6, "Phased Implementation Roadmap & Maturity Horizon", 
        ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')

phases = [
    ("Phase 0 (Done)\nGround-Truth Sim\nNeon DB & Grounding", 0.9, "#dcfce7", "#15803d"),
    ("Phase 1-2 (Current)\nReconciliation &\nSignificance ML", 2.7, "#e0f2fe", "#0369a1"),
    ("Phase 3-4 (Next)\nCross-KPI & Decomp\nDimensional Analysis", 4.5, "#e0f2fe", "#0369a1"),
    ("Phase 5a-c & 6-9\nFingerprint, Debate\n& Counterfactual SCM", 6.3, "#fef3c7", "#b45309"),
    ("Phase 10-11 & Prod\nPersona Routing &\nEnterprise Scaling", 8.1, "#f3e8ff", "#6b21a8")
]

for title, x, bg, border in phases:
    rect = patches.FancyBboxPatch((x-0.75, 1.2), 1.5, 1.8, boxstyle="round,pad=0.06", facecolor=bg, edgecolor=border, linewidth=1.4)
    ax.add_patch(rect)
    ax.text(x, 2.1, title, ha='center', va='center', fontsize=7, fontweight='bold', color='#1e293b')

for x in [1.7, 3.5, 5.3, 7.1]:
    ax.annotate('', xy=(x+0.2, 2.1), xytext=(x-0.05, 2.1), arrowprops=dict(arrowstyle="->", color="#475569", lw=1.5))

plt.tight_layout()
plt.savefig("fig_roadmap.png", dpi=300, bbox_inches='tight')
plt.close()

print("All 5 diagrams generated successfully!")
