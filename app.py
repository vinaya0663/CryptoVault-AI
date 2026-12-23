from crypto.rsa import generate_keys

from flask import Flask, render_template, request, redirect, session

from vault.backup import create_backup

from crypto.aes import encrypt_data, decrypt_data

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from config import Config
from database.models import (
    db,
    User,
    Credential,
    ActivityLog
)

from crypto.password_ai import (
    generate_password,
    password_strength
)

app = Flask(__name__)

app.config.from_object(Config)
app.secret_key = None  # Set a private key before running

db.init_app(app)

with app.app_context():
    db.create_all()


# HOME
@app.route('/')
def home():
    return render_template("index.html")


# PASSWORD GENERATOR
@app.route('/generate-password')
def password_generator():

    if 'user_id' not in session:
        return redirect('/login')

    password = generate_password()

    return f"Generated Password: {password}"


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == "POST":

        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(
            username=username
        ).first()

        if user and check_password_hash(
            user.password_hash,
            password
        ):

            session['user_id'] = user.id
            session['username'] = user.username

            log = ActivityLog(
                user_id=user.id,
                activity="User Logged In"
            )

            db.session.add(log)
            db.session.commit()

            return redirect('/dashboard')

        return "Invalid Username or Password"

    return render_template("login.html")


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == "POST":

        fullname = request.form['fullname']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']

        hashed_password = generate_password_hash(password)

        new_user = User(
            fullname=fullname,
            email=email,
            username=username,
            password_hash=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect('/login')

    return render_template("register.html")


# DASHBOARD
@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    total_credentials = Credential.query.filter_by(
        user_id=session['user_id']
    ).count()

    return render_template(
        'dashboard.html',
        username=session['username'],
        total_credentials=total_credentials
    )


# VAULT
@app.route('/vault', methods=['GET', 'POST'])
def vault():

    if 'user_id' not in session:
        return redirect('/login')

    if request.method == "POST":

        website = request.form['website']
        username = request.form['username']
        password = request.form['password']

        new_credential = Credential(
            user_id=session['user_id'],
            website=website,
            username=username,
            password=encrypt_data(password)
        )

        db.session.add(new_credential)

        log = ActivityLog(
            user_id=session['user_id'],
            activity=f"Added {website}"
        )

        db.session.add(log)

        db.session.commit()

    search = request.args.get('search', '')

    credentials = Credential.query.filter_by(
        user_id=session['user_id']
    ).filter(
        Credential.website.contains(search)
    ).all()

    return render_template(
        "vault.html",
        credentials=credentials
    )


# LOGS
@app.route('/logs')
def logs():

    if 'user_id' not in session:
        return redirect('/login')

    user_logs = ActivityLog.query.filter_by(
        user_id=session['user_id']
    ).all()

    return render_template(
        "logs.html",
        logs=user_logs
    )

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_credential(id):

    if 'user_id' not in session:
        return redirect('/login')

    credential = Credential.query.get_or_404(id)

    if request.method == "POST":

        credential.website = request.form['website']
        credential.username = request.form['username']
        credential.password = encrypt_data(
            request.form['password']
        )

        db.session.commit()

        return redirect('/vault')

    return render_template(
        "edit.html",
        credential=credential
    )
    
# DELETE
@app.route('/delete/<int:id>')
def delete_credential(id):

    if 'user_id' not in session:
        return redirect('/login')

    credential = Credential.query.get_or_404(id)

    if credential.user_id != session['user_id']:
        return "Unauthorized"

    log = ActivityLog(
        user_id=session['user_id'],
        activity=f"Deleted {credential.website}"
    )

    db.session.add(log)

    db.session.delete(credential)

    db.session.commit()

    return redirect('/vault')

@app.route('/backup')
def backup():

    if 'user_id' not in session:
        return redirect('/login')

    credentials = Credential.query.filter_by(
        user_id=session['user_id']
    ).all()

    result = create_backup(credentials)

    return result

# LOGOUT
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')

# RSA KEY GENERATION
@app.route('/generate-rsa')
def rsa_keys():

    if 'user_id' not in session:
        return redirect('/login')

    result = generate_keys()

    return result




if __name__ == "__main__":
    app.run(debug=True)