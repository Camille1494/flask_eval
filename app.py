from flask import Flask, render_template, request, redirect
from database import Database

app = Flask(__name__)

# Liste globale de l'utilisateur connecté
connected_users = []

@app.route('/')
def index():
    return render_template('index.html', connected_users=connected_users)

@app.route('/login', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        db = Database()
        user = db.get_user(email, password)
        if user:
                connected_users.clear()
                connected_users.append(email)
                message = 'success'
        elif not user:
                message = 'Mot de passe incorrect.'
        else:
            message = 'Identifiants incorrects.'
    return render_template('login.html', message=message)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    message = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        confirm = request.form['confirm']
        if password != confirm:
            message = 'Les mots de passe ne correspondent pas.'
        elif len(password) < 6:
            message = 'Le mot de passe doit contenir au moins 6 caractères.'
        elif not '@' in email:
            message = 'Email invalide.'
        else:
            db = Database()
            if db.email_exists(email):
                message = 'Cet email est déjà utilisé.'
            else:
                db.create_user(email, password)
                message = 'success'
    return render_template('signup.html', message=message)

@app.route('/logout')
def logout():
    connected_users.clear()
    return redirect('/')

app.debug = True
app.run()