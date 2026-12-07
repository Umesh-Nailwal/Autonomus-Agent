from flask import Blueprint, render_template, request, jsonify, session
from service.llm_call import generate_call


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
            )
    return render_template("index.html", avatar= avatar)

@main.route("/api/generate", methods=["POST"])
def generate():
    user_input = request.form.get("message")

    if not user_input:
        return jsonify({ "error" : True, "message": "Invalid input or the message is empty" })

    try:
        answer = generate_call(user_input)
    except Exception as e:
        return jsonify({"error":True, "message": e})
    
    return jsonify({ "ok": True, "message": answer})