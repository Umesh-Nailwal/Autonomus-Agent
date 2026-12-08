from app import create_app

app =create_app()

if __name__ == "__main__":
    app.run()
    print(app.config['SESSION_TYPE'])