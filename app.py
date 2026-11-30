

import streamlit as st
import pulp
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="PL-Optimizer", layout="wide")

st.title("PL-Optimizer")
st.subheader("Résolution graphique et numérique d'un problème de programmation linéaire à deux variables")

st.write(
    "Cette application permet de résoudre un problème de programmation "
    "linéaire à deux variables en utilisant PuLP et une représentation graphique."
)

st.sidebar.header("Paramètres du problème")

sens = st.sidebar.selectbox(
    "Sens de l'optimisation",
    ["Maximisation", "Minimisation"]
)

cx = st.sidebar.number_input("Coefficient de x dans Z", value=3.0, step=1.0)
cy = st.sidebar.number_input("Coefficient de y dans Z", value=2.0, step=1.0)

st.sidebar.subheader("Contraintes")

n = st.sidebar.number_input(
    "Nombre de contraintes",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

contraintes = []

for i in range(int(n)):
    st.sidebar.markdown(f"### Contrainte {i + 1}")

    a = st.sidebar.number_input(
        f"Coefficient de x ({i + 1})",
        value=1.0,
        step=1.0,
        key=f"a_{i}"
    )

    b = st.sidebar.number_input(
        f"Coefficient de y ({i + 1})",
        value=1.0,
        step=1.0,
        key=f"b_{i}"
    )

    relation = st.sidebar.selectbox(
        f"Relation ({i + 1})",
        ["<=", ">=", "="],
        key=f"rel_{i}"
    )

    rhs = st.sidebar.number_input(
        f"Membre droit ({i + 1})",
        value=4.0,
        step=1.0,
        key=f"rhs_{i}"
    )

    contraintes.append((a, b, relation, rhs))

if st.button("Résoudre le problème", type="primary"):

    if sens == "Maximisation":
        prob = pulp.LpProblem("Probleme_PL", pulp.LpMaximize)
    else:
        prob = pulp.LpProblem("Probleme_PL", pulp.LpMinimize)

    x = pulp.LpVariable(name="x", lowBound=0, cat="Continuous")
    y = pulp.LpVariable(name="y", lowBound=0, cat="Continuous")

    prob += cx * x + cy * y

    for i, (a, b, relation, rhs) in enumerate(contraintes):

        expression = a * x + b * y

        if relation == "<=":
            prob += expression <= rhs

        elif relation == ">=":
            prob += expression >= rhs

        else:
            prob += expression == rhs

    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    statut = pulp.LpStatus[prob.status]

    st.subheader("Résultat de la résolution")
    st.write(f"Statut : **{statut}**")

    if statut == "Optimal":

        valeur_x = pulp.value(x)
        valeur_y = pulp.value(y)
        valeur_z = pulp.value(prob.objective)

        col1, col2, col3 = st.columns(3)

        col1.metric("Valeur optimale de x", f"{valeur_x:.4f}")
        col2.metric("Valeur optimale de y", f"{valeur_y:.4f}")
        col3.metric("Valeur optimale de Z", f"{valeur_z:.4f}")

        st.subheader("Vérification des contraintes")

        for i, (a, b, relation, rhs) in enumerate(contraintes):

            lhs = a * valeur_x + b * valeur_y

            if relation == "<=":
                respecte = lhs <= rhs + 1e-6

            elif relation == ">=":
                respecte = lhs >= rhs - 1e-6

            else:
                respecte = abs(lhs - rhs) <= 1e-6

            resultat_txt = "Respectée" if respecte else "Non respectée"

            st.write(
                f"Contrainte {i + 1} : "
                f"{a}x + {b}y {relation} {rhs} | "
                f"Valeur obtenue : {lhs:.4f} | {resultat_txt}"
            )

        st.write(f"Fonction objectif : Z = {cx}x + {cy}y")

       

import streamlit as st
import pulp
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="PL-Optimizer", layout="wide")

st.title("PL-Optimizer")
st.subheader("Résolution graphique et numérique d'un problème de programmation linéaire à deux variables")

st.write(
    "Cette application permet de résoudre un problème de programmation "
    "linéaire à deux variables en utilisant PuLP et une représentation graphique."
)

st.sidebar.header("Paramètres du problème")

sens = st.sidebar.selectbox(
    "Sens de l'optimisation",
    ["Maximisation", "Minimisation"]
)

cx = st.sidebar.number_input("Coefficient de x dans Z", value=3.0, step=1.0)
cy = st.sidebar.number_input("Coefficient de y dans Z", value=2.0, step=1.0)

st.sidebar.subheader("Contraintes")

n = st.sidebar.number_input(
    "Nombre de contraintes",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

contraintes = []

for i in range(int(n)):
    st.sidebar.markdown(f"### Contrainte {i + 1}")

    a = st.sidebar.number_input(
        f"Coefficient de x ({i + 1})",
        value=1.0,
        step=1.0,
        key=f"a_{i}"
    )

    b = st.sidebar.number_input(
        f"Coefficient de y ({i + 1})",
        value=1.0,
        step=1.0,
        key=f"b_{i}"
    )

    relation = st.sidebar.selectbox(
        f"Relation ({i + 1})",
        ["<=", ">=", "="],
        key=f"rel_{i}"
    )

    rhs = st.sidebar.number_input(
        f"Membre droit ({i + 1})",
        value=4.0,
        step=1.0,
        key=f"rhs_{i}"
    )

    contraintes.append((a, b, relation, rhs))

if st.button("Résoudre le problème", type="primary"):

    if sens == "Maximisation":
        prob = pulp.LpProblem("Probleme_PL", pulp.LpMaximize)
    else:
        prob = pulp.LpProblem("Probleme_PL", pulp.LpMinimize)

    x = pulp.LpVariable(name="x", lowBound=0, cat="Continuous")
    y = pulp.LpVariable(name="y", lowBound=0, cat="Continuous")

    prob += cx * x + cy * y

    for i, (a, b, relation, rhs) in enumerate(contraintes):

        expression = a * x + b * y

        if relation == "<=":
            prob += expression <= rhs

        elif relation == ">=":
            prob += expression >= rhs

        else:
            prob += expression == rhs

    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    statut = pulp.LpStatus[prob.status]

    st.subheader("Résultat de la résolution")
    st.write(f"Statut : **{statut}**")

    if statut == "Optimal":

        valeur_x = pulp.value(x)
        valeur_y = pulp.value(y)
        valeur_z = pulp.value(prob.objective)

        col1, col2, col3 = st.columns(3)

        col1.metric("Valeur optimale de x", f"{valeur_x:.4f}")
        col2.metric("Valeur optimale de y", f"{valeur_y:.4f}")
        col3.metric("Valeur optimale de Z", f"{valeur_z:.4f}")

        st.subheader("Vérification des contraintes")

        for i, (a, b, relation, rhs) in enumerate(contraintes):

            lhs = a * valeur_x + b * valeur_y

            if relation == "<=":
                respecte = lhs <= rhs + 1e-6

            elif relation == ">=":
                respecte = lhs >= rhs - 1e-6

            else:
                respecte = abs(lhs - rhs) <= 1e-6

            resultat_txt = "Respectée" if respecte else "Non respectée"

            st.write(
                f"Contrainte {i + 1} : "
                f"{a}x + {b}y {relation} {rhs} | "
                f"Valeur obtenue : {lhs:.4f} | {resultat_txt}"
            )

        st.write(f"Fonction objectif : Z = {cx}x + {cy}y")

        st.subheader("Représentation graphique")

        candidats = [10.0]

        for a, b, relation, rhs in contraintes:

            if abs(a) > 1e-9:
                candidats.append(abs(rhs / a))

            if abs(b) > 1e-9:
                candidats.append(abs(rhs / b))

        limite = max(10, min(max(candidats) * 1.5, 1000))

        X = np.linspace(0, limite, 400)
        Y = np.linspace(0, limite, 400)

        XX, YY = np.meshgrid(X, Y)

        masque = (XX >= 0) & (YY >= 0)

        for a, b, relation, rhs in contraintes:

            expression = a * XX + b * YY

            if relation == "<=":
                masque &= expression <= rhs + 1e-9

            elif relation == ">=":
                masque &= expression >= rhs - 1e-9

            else:
                masque &= np.abs(expression - rhs) <= 0.05

        fig, ax = plt.subplots(figsize=(9, 7))

        for i, (a, b, relation, rhs) in enumerate(contraintes):

            if abs(b) > 1e-9:
                Y_line = (rhs - a * X) / b

                ax.plot(
                    X,
                    Y_line,
                    label=f"Contrainte {i + 1}: {a}x + {b}y {relation} {rhs}"
                )

            elif abs(a) > 1e-9:
                X_line = rhs / a

                ax.axvline(
                    X_line,
                    label=f"Contrainte {i + 1}: {a}x {relation} {rhs}"
                )

        if np.any(masque):
            ax.contourf(
                XX,
                YY,
                masque.astype(int),
                levels=[0.5, 1.5],
                alpha=0.3
            )

        ax.scatter(
            valeur_x,
            valeur_y,
            color="red",
            s=100,
            label="Solution optimale"
        )

        ax.annotate(
            f"({valeur_x:.2f}, {valeur_y:.2f})",
            (valeur_x, valeur_y),
            xytext=(10, 10),
            textcoords="offset points"
        )

        ax.set_xlim(0, limite)
        ax.set_ylim(0, limite)
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("Zone admissible et solution optimale")
        ax.grid(True)
        ax.legend()

        st.pyplot(fig)

    elif statut == "Infeasible":

        st.error("Le problème ne possède pas de solution admissible.")

    elif statut == "Unbounded":

        st.warning("Le problème est non borné.")

    else:

        st.warning("Le problème n'a pas pu être résolu.")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Les variables x et y sont contraintes à être positives ou nulles."
)
st.subheader("Représentation graphique")

        candidats = [10.0]

        for a, b, relation, rhs in contraintes:

            if abs(a) > 1e-9:
                candidats.append(abs(rhs / a))

            if abs(b) > 1e-9:
                candidats.append(abs(rhs / b))

        limite = max(10, min(max(candidats) * 1.5, 1000))

        X = np.linspace(0, limite, 400)
        Y = np.linspace(0, limite, 400)

        XX, YY = np.meshgrid(X, Y)

        masque = (XX >= 0) & (YY >= 0)

        for a, b, relation, rhs in contraintes:

            expression = a * XX + b * YY

            if relation == "<=":
                masque &= expression <= rhs + 1e-9

            elif relation == ">=":
                masque &= expression >= rhs - 1e-9

            else:
                masque &= np.abs(expression - rhs) <= 0.05

        fig, ax = plt.subplots(figsize=(9, 7))

        for i, (a, b, relation, rhs) in enumerate(contraintes):

            if abs(b) > 1e-9:
                Y_line = (rhs - a * X) / b

                ax.plot(
                    X,
                    Y_line,
                    label=f"Contrainte {i + 1}: {a}x + {b}y {relation} {rhs}"
                )

            elif abs(a) > 1e-9:
                X_line = rhs / a

                ax.axvline(
                    X_line,
                    label=f"Contrainte {i + 1}: {a}x {relation} {rhs}"
                )

        if np.any(masque):
            ax.contourf(
                XX,
                YY,
                masque.astype(int),
                levels=[0.5, 1.5],
                alpha=0.3
            )

        ax.scatter(
            valeur_x,
            valeur_y,
            color="red",
            s=100,
            label="Solution optimale"
        )

        ax.annotate(
            f"({valeur_x:.2f}, {valeur_y:.2f})",
            (valeur_x, valeur_y),
            xytext=(10, 10),
            textcoords="offset points"
        )

        ax.set_xlim(0, limite)
        ax.set_ylim(0, limite)
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("Zone admissible et solution optimale")
        ax.grid(True)
        ax.legend()

        st.pyplot(fig)

    elif statut == "Infeasible":

        st.error("Le problème ne possède pas de solution admissible.")

    elif statut == "Unbounded":

        st.warning("Le problème est non borné.")

    else:

        st.warning("Le problème n'a pas pu être résolu.")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Les variables x et y sont contraintes à être positives ou nulles."
)
