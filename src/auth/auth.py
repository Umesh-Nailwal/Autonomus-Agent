from flask import Blueprint, render_template, request, redirect, session, url_for, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from src.auth.extension import login_required
from database.db import get_conn
from sqlite3 import IntegrityError

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for('main.home'))
    if request.method == "POST":
        conn = get_conn()

        try:
            data = request.form

            conn.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
               ( data["username"],generate_password_hash(data["password"]))
                )
            conn.commit()
            
            return redirect(url_for("auth.login"))

        except IntegrityError:
            conn.rollback()
            conn.commit()
            return jsonify({"error":True, "message": "Username already exists! try login"})

        finally:
            conn.close()
    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for('main.home'))
    if request.method == "POST":
        try: 
            conn = get_conn()
            data = request.form
        
            user = conn.execute(
            "SELECT * FROM users WHERE username=?",
            (data["username"],)
            ).fetchone()
            conn.close()

            if not user:
                return jsonify({"error":True, 
                "message":f"User with this username:{data['username']} doesn't exist"})
            
            if user and check_password_hash(user["password"], data["password"]):
                session["user_id"] = user["id"]              
                session["username"] = user["username"]
                return redirect(url_for("main.home"))
            else:
                jsonify({"error":True, "message":"Password is incorrect. Try again"})
        except Exception as e:
            return jsonify({"error":True, "message":e})

    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    return redirect(url_for("main.home"))