
from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Database connection function
def get_db_connection():
    return mysql.connector.connect(
        host="YOUR_DATABASE_HOST",
        user="YOUR_DATABASE_USER",
        password="YOUR_DATABASE_PASSWORD",
        database="YOUR_DATABASE_NAME"
    )


# For login
@app.route('/login', methods=['GET', 'POST'])
def login():

    msg = ''

    if request.method == 'POST' and 'username' in request.form:

        username = request.form['username']
        password = request.form['password']

        mydb = get_db_connection()
        mycursor = mydb.cursor()

        mycursor.execute(
            "SELECT * FROM LoginDetails WHERE Name = %s AND Password = %s",
            (username, password)
        )

        account = mycursor.fetchone()

        mycursor.close()
        mydb.close()

        if account:
            print('Login successful!')

            name = account[1]
            id = account[0]

            msg = 'Logged in Successfully'

            return render_template(
                'index.html',
                msg=msg,
                name=name,
                id=id
            )

        else:
            msg = 'Incorrect Credentials. Kindly check.'

            return render_template('login.html', msg=msg)

    return render_template('login.html', msg=msg)


# For logout
@app.route('/logout')
def logout():

    name = ''
    id = ''
    msg = 'Logged out successfully'

    return render_template(
        'login.html',
        msg=msg,
        name=name,
        id=id
    )


if __name__ == '__main__':
    app.run(debug=True)
