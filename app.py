from flask import Flask , render_template , request , url_for , session, redirect, flash
app = Flask(__name__)
app.secret_key = 'def23def4r4'

@app.route('/' , methods=['GET' , 'POST'])
def login():
    if request.method=='GET':
        return render_template("login.html")

    user_email = request.form['mail']
    user_password = request.form['pword']

    if user_email =='admin@gmail.com' and user_password=='12345':
        session['mail'] = user_email
        return redirect(url_for('admin'))

    flash("Invalid email or password", "error")
    return redirect(url_for('login'))

@app.route('/admin')
def admin():

    if 'mail' not in session:
        return redirect(url_for('login'))
    
    contacts_data = []
    with open('db.txt', 'r') as file:
        for line in file:
            data = line.strip().split('|')
            contacts_data.append(data)
    return render_template('admin.html', contacts=contacts_data)

@app.route('/add-contact', methods=['POST'])
def add_contact():
    if 'mail' not in session:
        return redirect(url_for('login'))
    country = request.form['country']

    if country == 'India':
        state = request.form['india']
    else:
        state = request.form['usa']

    city = request.form['city']
    area = request.form['city_area']
    hubs = request.form.getlist('hub')
    hubs = ', '.join(hubs)
    description = request.form['desc']

    with open('db.txt', 'a') as file:
        file.write(
            f"{country}|{state}|{city}|{area}|{hubs}|{description}\n"
        )
    return redirect(url_for('admin'))


@app.route('/delete-contact/<int:index>')
def delete_contact(index):

    if 'mail' not in session:
        return redirect(url_for('login'))

    # Read all records from file
    with open('db.txt', 'r') as file:
        lines = file.readlines()

    # Remove selected record
    if 0 <= index < len(lines):
        lines.pop(index)

    # Write remaining records back to file
    with open('db.txt', 'w') as file:
        file.writelines(lines)

    return redirect(url_for('admin'))


@app.route('/logout')
def logout():
    session.pop('mail' , None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)

