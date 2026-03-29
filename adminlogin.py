
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "neeraj-kumar"

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="transport"
    )


@app.route('/adminlogin', methods=['GET', 'POST'])
def adminlogin():
    error = None


    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM admin_login WHERE username=%s AND password=%s", (username, password))
        result = cursor.fetchone()

        cursor.close()
        conn.close()


        if result:
            session['username'] = username
            return  redirect(url_for("admin_dashboard"))
                   

        else:
            error = "Invalid credentials. Please try again."

            
        

    return render_template('adminlogin.html', error=error)  

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if 'username' not in session:
        return redirect('/adminlogin') 
    error = None
    success = None
    if request.method == 'POST':
        student_id = request.form['student_id']
        name = request.form['name']
        department = request.form['department']
        year = request.form['year']
        pickup_location = request.form['pickup_location']
        bus_number = request.form['bus_number']
        contact_number = request.form['contact_number']    
        username = request.form['username']
        password = request.form['password']

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO student (student_id, name, department, year, pickup_location, bus_number, contact_number,username,password)
                VALUES (%s, %s, %s, %s, %s, %s, %s,%s,%s)
            """, (student_id, name, department, year, pickup_location, bus_number, contact_number,username,password))
            conn.commit()
            cursor.close()
            conn.close()
            success= "Student added successfully!"
        except mysql.connector.IntegrityError:
            return "Student ID already exists!", 409
        except Exception as e:
            return f"Unexpected Error: {str(e)}", 500

    return render_template("addstudent.html",success=success,error=error)  # Show form if GET


@app.route('/student_view',methods=['GET','POST'])
def view():
    if 'username' not in session:
        return redirect('/adminlogin') 
    error = None
    students = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM student "),
        students=cursor.fetchall()
        cursor.close()
        conn.close()

        if not students:
            error = "No student entries found."
    except Exception as e:
        error = f"Error: {str(e)}"

    return render_template("studentview.html", students=students, error=error)
  

@app.route('/update_student', methods=['GET', 'POST'])
def update_student():
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Handle POST (update student)
    if request.method == 'POST':
        student_id = request.form['student_id']
        name = request.form['name']
        department = request.form['department']
        year = request.form['year']
        pickup_location = request.form['pickup_location']
        bus_number = request.form['bus_number']
        contact_number = request.form['contact_number']

        cursor.execute("""
            UPDATE student SET 
                name=%s, department=%s, year=%s,
                pickup_location=%s, bus_number=%s, contact_number=%s
            WHERE student_id=%s
        """, (name, department, year, pickup_location, bus_number, contact_number, student_id))
        conn.commit()

    # Always fetch latest data
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("update_student.html", students=students)


@app.route('/delete_student/<student_id>', methods=['POST'])
def delete_student(student_id):
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM student WHERE student_id = %s", (student_id))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/update_student')

@app.route('/add_bus', methods=['GET', 'POST'])
def add_bus():
    if 'username' not in session:
        return redirect('/adminlogin') 
    error = None
    success = None
    if request.method == 'POST':
        name = request.form['name']
        route = request.form['route']
        bus_no = request.form['bus_no']
        maximum_seating = request.form['maximum_seating']
        minimum_seating = request.form['minimum_seating']
        contact = request.form['contact']    
        address = request.form['address']
        

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO bus ( name, route, bus_no, maximum_seating, minimum_seating,contact,address)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, ( name, route, bus_no, maximum_seating, minimum_seating, contact,address))
            conn.commit()
            cursor.close()
            conn.close()
            success= "bus added successfully!"
        except mysql.connector.IntegrityError:
            return "bus already exists!", 409
        except Exception as e:
            return f"Unexpected Error: {str(e)}", 500

    return render_template("addbus.html",success=success,error=error)  # Show form if GET


@app.route('/busview',methods=['GET','POST'])
def busview():
    if 'username' not in session:
        return redirect('/adminlogin') 
    error = None
    buses = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM bus ")
        buses=cursor.fetchall()
        cursor.close()
        conn.close()

        if not buses:
            error = "No bus entries found."
    except Exception as e:
        error = f"Error: {str(e)}"

    return render_template("busview.html", buses=buses, error=error)


@app.route('/update_bus', methods=['GET', 'POST'])
def update_bus():
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Handle POST (update bus)
    if request.method == 'POST':
        id = request.form['id']
        name = request.form['name']
        route = request.form['route']
        bus_no = request.form['bus_no']
        maximum_seating = request.form['maximum_seating']
        minimum_seating = request.form['minimum_seating']
        contact = request.form['contact']
        address = request.form['address']

        cursor.execute("""
            UPDATE bus SET 
                name=%s, route=%s, bus_no=%s,
                maximum_seating=%s, minimum_seating=%s, contact=%s, address=%s
            WHERE id=%s
        """, ( name, route, bus_no, maximum_seating, minimum_seating, contact, address,id))
        conn.commit()

    # Always fetch latest data
    cursor.execute("SELECT * FROM bus")
    buses = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("update_bus.html", buses=buses)


@app.route('/delete_bus/<id>', methods=['POST'])
def delete_bus(id):
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bus WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/update_bus')





# View all notifications
@app.route('/admin_notification')
def admin_notification():
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM notifications ORDER BY date_time DESC")
    notifications = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("admin_notification.html", notifications=notifications)


# Add notification
@app.route('/add_notification', methods=['GET', 'POST'])
def add_notification():
    if 'username' not in session:
        return redirect('/adminlogin')

    message = None
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['message']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO notifications (title, message) VALUES (%s, %s)", (title, content))
        conn.commit()
        cursor.close()
        conn.close()
        message = "Notification added successfully."

    return render_template("add_notification.html", message=message)


@app.route('/admin_message',methods=['GET', 'POST'])
def admin_message():
    if 'username' not in session:
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM messages ORDER BY date_time DESC")
    messages = cursor.fetchall()

    cursor.close()
    conn.close()

    if not messages:
        return "message not found", 404

    return render_template("admin_message.html", messages=messages)







@app.route('/contact', methods=['GET', 'POST'])
def contact():
    error = None
    success = None
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone_no = request.form['phone_no']
        role = request.form['role']
        message = request.form['message']
        terms_accepted = 'terms' in request.form

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO messages (name, email, phone_no, role, message, terms_accepted)
                VALUES (%s, %s, %s, %s, %s,%s)
            """, ( name, email, phone_no, role, message,terms_accepted))
            conn.commit()
            cursor.close()
            conn.close()
            success= "Message sent successfully!"
        except mysql.connector.IntegrityError:
            return "error!", 409
        except Exception as e:
            return f"Unexpected Error: {str(e)}", 500

    return render_template("contact.html",success=success,error=error)




# ---------------------- ADMIN ROUTE: View All Bus Locations ----------------------
@app.route('/admin_map')
def admin_map():
    if 'username' not in session :
        return redirect('/adminlogin')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM bus_location")
    all_locations = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin_map.html", locations=all_locations)


@app.route('/admin_bus_locations')
def admin_bus_locations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM bus_location")
    locations = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(locations)


@app.route('/admin_dashboard')
def admin_dashboard():
    # ✅ Only allow access if logged in as admin
    if 'username' not in session :
        return redirect(url_for('adminlogin'))

    # ✅ Fetch data from DB
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM student")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM bus")
    total_drivers = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM bus")
    total_buses = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(DISTINCT bus_no)
        FROM bus_location
        WHERE timestamp >= NOW() - INTERVAL 2 MINUTE
    """)
    buses_on_route = cursor.fetchone()[0]
    cursor.close()
    conn.close()

    return render_template("admin.html",
                           total_students=total_students,
                           total_drivers=total_drivers,
                           total_buses=total_buses,
                           buses_on_route=buses_on_route)




@app.route('/logout')
def logout():
    session.pop('username', None)
    return render_template('index.html')



@app.route('/')
def index():
    return render_template('index.html')


if __name__ == "__main__":
    app.run(debug=True)


