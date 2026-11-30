



   

        
import streamlit as st
import pulp
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="PL-Optimizer",
    layout="wide"
)

st.title("PL-Optimizer")
st.subheader("Resolution graphique et numerique d'un probleme de programmation lineaire")

st.write(
    "Cette application permet de resoudre un probleme de programmation "
    "lineaire a deux variables en utilisant PuLP et une representation graphique."
)


st.sidebar.header("Parametres du probleme")

sens = st.sidebar.selectbox(
    "Sens de l'optimisation",
    ["Maximisation", "Minimisation"]
)

cx = st.sidebar.number_input(
    "Coefficient de x dans Z",
    value=3.0,
    step=1.0
)

cy = st.sidebar.number_input(
    "Coefficient de y dans Z",
    value=2.0,
    step=1.0
)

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


if st.button("Resoudre le probleme", type="primary"):

    
    if sens == "Maximisation":
        prob = pulp.LpProblem(
            "Probleme_PL",
            pulp.LpMaximize
        )
    else:
        prob = pulp.LpProblem(
            "Probleme_PL",
            pulp.LpMinimize
        )


    x = pulp.LpVariable("x", lowBound=0, cat="Continuous")
    y = pulp.LpVariable("y", lowBound=0, cat="Continuous")

   
    prob += cx * x + cy * y, "Fonction_objective"

   
    for i, (a, b, relation, rhs) in enumerate(contraintes):

        expression = a * x + b * y

        if relation == "<=":
            prob += expression <= rhs, f"Contrainte_{i+1}"

        elif relation == ">=":
            prob += expression >= rhs, f"Contrainte_{i+1}"

        else:
            prob += expression == rhs, f"Contrainte_{i+1}"

   
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    statut = pulp.LpStatus[prob.status]

    st.subheader("Resultat de la resolution")

    st.write(f"Statut : **{statut}**")

    if statut == "Optimal":

        valeur_x = pulp.value(x)
        valeur_y = pulp.value(y)
        valeur_z = pulp.value(prob.objective)

        col1, col2, col3 = st.columns(3)

        col1.metric("Valeur optimale de x", f"{valeur_x:.4f}")
        col2.metric("Valeur optimale de y", f"{valeur_y:.4f}")
        col3.metric("Valeur optimale de Z", f"{valeur_z:.4f}")

        

        st.subheader("Verification des contraintes")

        for i, (a, b, relation, rhs) in enumerate(contraintes):

            lhs = a * valeur_x + b * valeur_y

            if relation == "<=":
                respecte = lhs <= rhs + 1e-6

            elif relation == ">=":
                respecte = lhs >= rhs - 1e-6

            else:
                respecte = abs(lhs - rhs) <= 1e-6

            resultat = "Respectee" if respecte else "Non respectee"

            st.write(
                f"Contrainte {i+1} : "
                f"{a}x + {b}y {relation} {rhs} "
                f"| Valeur obtenue : {lhs:.4f} "
                f"| {resultat}"
            )

        st.write(
            f"Fonction objective : Z = {cx}x + {cy}y"
        )


        st.subheader("Representation graphique")

        candidats = [10.0]

        for a, b, relation, rhs in contraintes:

            if abs(a) > 1e-9:
                candidats.append(abs(rhs / a))

            if abs(b) > 1e-9:
                candidats.append(abs(rhs / b))

        limite = min(max(candidats) * 1.5 + 2, 1000)

        limite = max(limite, 10)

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
                    label=f"Contrainte {i+1}: {a}x + {b}y {relation} {rhs}"
                )

            elif abs(a) > 1e-9:

                X_line = rhs / a

                ax.axvline(
                    X_line,
                    label=f"Contrainte {i+1}: {a}x {relation} {rhs}"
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
            marker="o",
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

        st.error(
            "Le probleme ne possede pas de solution admissible. "
            "Les contraintes sont incompatibles."
        )

    elif statut == "Unbounded":

        st.warning(
            "Le probleme est non borne : "
            "la fonction objective peut augmenter ou diminuer sans limite."
        )

    else:

        st.warning(
            "Le probleme n'a pas pu etre resolu. "
            "Verifiez les donnees saisies."
        )



st.sidebar.markdown("---")
st.sidebar.caption(
    "Les variables x et y sont contraintes a etre positives ou nulles."
)
