from flask import Blueprint, render_template, request, jsonify, session
from service.llm_call import generate_call
from service.memory import add_history

main =Blueprint("main",__name__)

@main.route("/", methods=["POST","GET"])
def home():
    avatar = ""

    if "user_id" in session:
        names = session.get("username", "").split()
        if names:
            avatar = (
                names[0][0] + names[1][0]
                if len(names) > 1
                else names[0][0]
            ).upper()
    return render_template("index.html", avatar= avatar)

@main.route("/api/generate", methods=["POST"])
def generate():
    user_input = request.form.get("message")

    if not user_input:
        return jsonify({ "error" : True, "message": "Invalid input or the message is empty" })

    try:
        user_id = session["user_id"] or "Guest"
        answer = generate_call(user_id, 'user', user_input)
        add_history(user_id, 'assistent', answer)
    except Exception as e:
        return jsonify({"error":True, "message": e})
    
    return jsonify({ "ok": True, "message": answer})