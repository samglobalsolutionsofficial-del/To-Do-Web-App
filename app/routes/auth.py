from flask import Blueprint, render_template, redirect, url_for, flash, request, session

auth_bp = Blueprint('auth', __name__)

USER_CREDENTIALS = {
    'username': 'Sameer',
    'password': 'Iqra'
}

@auth_bp.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
            session['user'] = username
            flash('Login Successful', 'success')
            return redirect(url_for('tasks.view_tasks'))
        else:
            flash('Invalid username or password', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    flash('Logged Out', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/register', methods=['POST', 'GET'])
def register():
    flash('Registration is not available. Please use the default credentials.', 'info')
    return redirect(url_for('auth.login'))




