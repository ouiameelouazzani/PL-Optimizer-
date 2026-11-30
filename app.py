
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pulp
from itertools import combinations

st.set_page_config(page_title="PL Optimizer", page_icon="📊", layout="wide")

st.title("📊 PL Optimizer")
st.subheader("Résolution graphique et numérique d'un problème de programmation linéaire")

st.markdown("""
Cette application permet de résoudre un problème de programmation linéaire
à deux variables par l'approche graphique et par la bibliothèque PuLP.
""")

st.sidebar.header("Paramètres du problème")

sense = st.sidebar.selectbox("Sens de l'optimisation", ["Maximisation", "Minimisation"])

c1 = st.sidebar.number_input("Coefficient de x dans Z", value=3.0)
c2 = st.sidebar.number_input("Coefficient de y dans Z", value=2.0)

st.sidebar.markdown("### Contraintes")

n = st.sidebar.number_input("Nombre de contraintes", min_value=1, max_value=10, value=2, step=1)

constraints = []

for i in range(int(n)):
    st.sidebar.markdown(f"**Contrainte {i+1}**")
    a = st.sidebar.number_input(f"Coefficient de x ({i+1})", value=float(i+1), key=f"a{i}")
    b = st.sidebar.number_input(f"Coefficient de y ({i+1})", value=1.0, key=f"b{i}")
    op = st.sidebar.selectbox("Relation", ["<=", ">=", "="], key=f"op{i}")
    rhs = st.sidebar.number_input(f"Membre droit ({i+1})", value=float(4+i), key=f"r{i}")
    constraints.append((a, b, op, rhs))

x_nonneg = st.sidebar.checkbox("x ≥ 0", value=True)
y_nonneg = st.sidebar.checkbox("y ≥ 0", value=True)

xmax = st.sidebar.number_input("Limite graphique de x", value=10.0, min_value=1.0)
ymax = st.sidebar.number_input("Limite graphique de y", value=10.0, min_value=1.0)

if st.button("Résoudre le problème", type="primary"):

    # MODELE PULP
    model = pulp.LpProblem(
        "PL_Optimizer",
        pulp.LpMaximize if sense == "Maximisation" else pulp.LpMinimize
    )

    x = pulp.LpVariable("x", lowBound=0 if x_nonneg else None)
    y = pulp.LpVariable("y", lowBound=0 if y_nonneg else None)

    model += c1*x + c2*y

    for i, (a, b, op, rhs) in enumerate(constraints):
        if op == "<=":
            model += a*x + b*y <= rhs
        elif op == ">=":
            model += a*x + b*y >= rhs
        else:
            model += a*x + b*y == rhs

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    status = pulp.LpStatus[model.status]

    st.header("Résultat numérique avec PuLP")
    st.write("**Statut :**", status)

    if status == "Optimal":
        xv = pulp.value(x)
        yv = pulp.value(y)
        zv = pulp.value(model.objective)

        col1, col2, col3 = st.columns(3)
        col1.metric("Valeur de x", round(xv, 4))
        col2.metric("Valeur de y", round(yv, 4))
        col3.metric("Valeur optimale Z", round(zv, 4))

        st.success("Solution optimale trouvée.")

        # GRAPHIQUE
        fig, ax = plt.subplots(figsize=(8, 6))

        xx = np.linspace(-xmax if not x_nonneg else 0, xmax, 500)
        yy = np.linspace(-ymax if not y_nonneg else 0, ymax, 500)

        X, Y = np.meshgrid(xx, yy)

        feasible = np.ones(X.shape, dtype=bool)

        for a, b, op, rhs in constraints:
            expression = a*X + b*Y
            if op == "<=":
                feasible &= expression <= rhs
            elif op == ">=":
                feasible &= expression >= rhs
            else:
                feasible &= np.isclose(expression, rhs, atol=0.05)

        if x_nonneg:
            feasible &= X >= 0
        if y_nonneg:
            feasible &= Y >= 0

        ax.contourf(X, Y, feasible, levels=[0.5, 1.5], alpha=0.3)

        for i, (a, b, op, rhs) in enumerate(constraints):
            if abs(b) > 1e-10:
                yline = (rhs - a*xx)/b
                ax.plot(xx, yline, label=f"Contrainte {i+1}")
            elif abs(a) > 1e-10:
                ax.axvline(rhs/a, label=f"Contrainte {i+1}")

        if x_nonneg:
            ax.axvline(0, color="black")
        if y_nonneg:
            ax.axhline(0, color="black")

        ax.scatter(xv, yv, color="red", s=100, label="Solution optimale")
        ax.annotate(f"({xv:.2f}, {yv:.2f})", (xv, yv))

        ax.set_xlim(-xmax if not x_nonneg else 0, xmax)
        ax.set_ylim(-ymax if not y_nonneg else 0, ymax)
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("Représentation graphique du PL")
        ax.grid(True)
        ax.legend()

        st.header("Approche graphique")
        st.pyplot(fig)

        st.header("Vérification des contraintes")

        for i, (a, b, op, rhs) in enumerate(constraints):
            val = a*xv + b*yv
            st.write(
                f"Contrainte {i+1} : {a}x + {b}y = {val:.4f} "
                f"(relation {op} {rhs})"
            )

    else:
        st.warning("Le problème ne possède pas de solution optimale exploitable.")

