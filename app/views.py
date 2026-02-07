from flask import render_template, request, redirect, url_for, session
from app import app
from app.db import get_db, init_db
from datetime import datetime
from flask import session
from flask import request, jsonify
from app.auth import create_access_token, create_refresh_token, verify_refresh, token_required


# Initialisation base
with app.app_context():
    init_db()


# -----------------------------------------
# PAGE D'ACCUEIL (LISTE DES PRODUITS)
# -----------------------------------------
@app.route("/")
def index():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM produits")
    produits = cur.fetchall()
    return render_template("index.html", produits=produits)


# -----------------------------------------
# INSCRIPTION
# -----------------------------------------
@app.route("/inscription", methods=["GET", "POST"])
def inscription():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()

        try:
            cur.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))
            conn.commit()
        except:
            return render_template("inscription.html", error="Email déjà utilisé")

        return redirect(url_for("connexion"))

    return render_template("inscription.html")


# -----------------------------------------
# CONNEXION
# -----------------------------------------
@app.route("/connexion", methods=["GET", "POST"])
def connexion():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = cur.fetchone()

        if user:
            session["user"] = {"id": user["id"], "email": user["email"]}
            return redirect(url_for("index"))

        return render_template("connexion.html", error=True)

    return render_template("connexion.html")


# -----------------------------------------
# DÉCONNEXION
# -----------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


# -----------------------------------------
# AJOUT PRODUIT (ADMIN)
# -----------------------------------------
@app.route("/ajout-produit", methods=["GET", "POST"])
def ajout_produit():
    if request.method == "POST":
        nom = request.form["nom"]
        categorie = request.form["categorie"]
        prix = request.form["prix"]
        description = request.form["description"]
        stock = request.form["stock"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO produits (nom, categorie, prix, description, stock)
            VALUES (?, ?, ?, ?, ?)
        """, (nom, categorie, prix, description, stock))
        conn.commit()

        return redirect(url_for("index"))

    return render_template("ajout_produit.html")


# -----------------------------------------
# PAGE PRODUIT
# -----------------------------------------
@app.route("/produit/<int:id>")
def produit(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM produits WHERE id=?", (id,))
    prod = cur.fetchone()
    return render_template("produit.html", produit=prod)


# -----------------------------------------
# AJOUT PANIER
# -----------------------------------------
@app.route("/ajouter_panier/<int:id>")
def ajouter_panier(id):
    if "panier" not in session:
        session["panier"] = {}

    panier = session["panier"]
    panier[str(id)] = panier.get(str(id), 0) + 1
    session["panier"] = panier

    return redirect(url_for("panier"))


# -----------------------------------------
# PANIER
# -----------------------------------------
@app.route("/panier")
def panier():
    panier = session.get("panier", {})
    items = []
    total = 0

    conn = get_db()
    cur = conn.cursor()

    for prod_id, qty in panier.items():
        cur.execute("SELECT * FROM produits WHERE id=?", (prod_id,))
        produit = cur.fetchone()

        if produit:
            subtotal = produit["prix"] * qty
            total += subtotal

            items.append({
                "produit": produit,
                "quantite": qty,
                "subtotal": subtotal
            })

    return render_template("panier.html", items=items, total=total)


# -----------------------------------------
# VALIDER COMMANDE
# -----------------------------------------
@app.route("/valider_commande")
def valider_commande():
    if "user" not in session:
        return redirect(url_for("connexion"))

    panier = session.get("panier", {})
    if not panier:
        return redirect(url_for("panier"))

    user_id = session["user"]["id"]
    total = 0

    conn = get_db()
    cur = conn.cursor()

    # Calcul du total
    for prod_id, qty in panier.items():
        cur.execute("SELECT prix FROM produits WHERE id=?", (prod_id,))
        prix = cur.fetchone()["prix"]
        total += prix * qty

    # Enregistrer la commande
    cur.execute("INSERT INTO commandes (user_id, total, date) VALUES (?, ?, ?)",
                (user_id, total, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()

    # Vider panier
    session["panier"] = {}

    return redirect(url_for("commandes"))


# -----------------------------------------
# MES COMMANDES
# -----------------------------------------
@app.route("/commandes")
def commandes():
    if "user" not in session:
        return redirect(url_for("connexion"))

    user_id = session["user"]["id"]

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM commandes WHERE user_id=?", (user_id,))
    orders = cur.fetchall()

    return render_template("commandes.html", commandes=orders)


#######################################################################################
########################################################################################
# FAUSSE base d'utilisateurs (exemple)

USERS = {
    "ghita": "1234",
    "admin": "admin",
    "ghita@ghita.com":"ghita123"
}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username not in USERS or USERS[username] != password:
        return jsonify({"error": "Identifiants incorrects"}), 401

    access = create_access_token(username)
    refresh = create_refresh_token(username)

    return jsonify({
        "access_token": access,
        "refresh_token": refresh
    })


@app.route("/profile", methods=["GET"])
@token_required
def profile():
    return jsonify({
        "message": "Profil chargé",
        "user_id": request.user_id
    })

@app.route("/refresh", methods=["POST"])
def refresh_token():
    data = request.json
    refresh_token = data.get("refresh_token")

    if not refresh_token:
        return jsonify({"error": "Refresh token manquant"}), 400

    try:
        payload = verify_refresh(refresh_token)
        user_id = payload["sub"]
    except Exception as e:
        return jsonify({"error": str(e)}), 401

    new_access = create_access_token(user_id)

    return jsonify({"access_token": new_access})
 



