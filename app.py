from flask import Flask, request, render_template, redirect, url_for, flash
import sqlite3
import secrets

app = Flask(__name__)
app.secret_key = 'AMoasajks'

@app.route('/')
def index():
  return render_template('index.html')

@app.route('/to_regist', methods = ['GET', 'POST'])
def regist():
  return render_template('sign_in.html')

def generate_id():
  return secrets.randbelow(10000000) 

@app.route('/sign_in_position', methods=['POST'])
def sign_in():
  if request.method == 'POST':
    name = request.form.get('name_emp').capitalize()
    position = request.form.get('position') 
    conn = sqlite3.connect('account.db')
    cursor = conn.cursor()

    random_id = generate_id()

    query = """
    CREATE TABLE IF NOT EXISTS account (
    id INTEGER PRIMARY KEY, 
    Name TEXT, 
    Position TEXT )
    """
    try:
      cursor.execute(query)
      conn.commit()
    except Exception as e:
      print(e)

    insert_query = "INSERT INTO account (id, Name, Position) VALUES (?, ?, ?)"

    try:
      cursor.execute(insert_query, (random_id,name, position))
      conn.commit()
    except Exception as e:
      print(e)

    Check_query = "SELECT Name, Position FROM account WHERE Name = ?"

  try:
    cursor.execute(Check_query) 
    user_rec = cursor.fetchone()

    if user_rec:
      db_name, db_position = user_rec
      if db_position == 'Human Resource':
        conn = sqlite3.connect('salary.db')
        cursor = conn.cursor()      
        query = """
        CREATE TABLE IF NOT EXISTS salary (
        id INTEGER PRIMARY KEY, 
        Name TEXT, 
        Role TEXT,
        Salary INTEGER, 
        Date TEXT  )
        """
        try:
            cursor.execute(query)
            conn.commit()
        except Exception as e:
            print(e)

        return render_template('human_resource.html')
      elif db_position == 'Employee':
        conn = sqlite3.connect('salary.db')
        cursor = conn.cursor()

        query = "SELECT Name, Role, Salary FROM salary WHERE Name = ?"
        try:
          cursor.execute(query, (name,))
          rows = cursor.fetchall()
          conn.commit()
        except Exception as e:
          print(e)
        finally:
          conn.close()
        return render_template('Employee.html', rows = rows)
      else:
        return "<h1>NO ACCOUNT MATCH</h1>", 404
   
  except Exception as e:
    print(e)
  finally:
    conn.close()
  flash("You have Registered, Please Log in Again", "success")
  return render_template('index.html')

  

@app.route('/to_login', methods=['POST', 'GET'])
def to_login_index():
  return render_template('login.html')

@app.route('/log_in', methods=['POST'])
def log_in():
  if request.method == 'POST':
    name = request.form.get('name_log_in').capitalize()
    conn = sqlite3.connect('account.db')
    cursor = conn.cursor()

    query = "SELECT Name, Position FROM account WHERE Name = ?"

    try:
      cursor.execute(query, (name,))
      user_rec = cursor.fetchone()

      if user_rec:
        db_name, db_position = user_rec
        if db_position == 'Human Resource':
          conn = sqlite3.connect('salary.db')
          cursor = conn.cursor()

          query = """
          CREATE TABLE IF NOT EXISTS salary (
          id INTEGER PRIMARY KEY, 
          Name TEXT, 
          Role TEXT,
          Salary INTEGER, 
          Date TEXT  )
          """
          try:
              cursor.execute(query)
              conn.commit()
          except Exception as e:
              print(e)
          return render_template('human_resource.html')
        
        elif db_position == 'Employee':
          conn = sqlite3.connect('salary.db')
          cursor = conn.cursor()

          query = "SELECT Name, Role, Salary FROM salary WHERE Name = ?"
          try:
            cursor.execute(query, (name,))
            rows = cursor.fetchall()
            conn.commit()
          except Exception as e:
            print(e)
          finally:
            conn.close
          return render_template('Employee.html', rows = rows)
      else:
        return render_template('not_found.html') , 404
    except Exception as e:
      print(e)
    finally:
      conn.close()
  
  return render_template('login.html')

@app.route('/human_resource_insert', methods=['GET', 'POST'])
def human_resource_main():
  if request.method == 'POST':
    employee_name = request.form.get('employee_name').capitalize()
    role = request.form.get('role').capitalize()
    salary = request.form.get('salary')
    join_date = request.form.get('join_date').capitalize()

    conn = sqlite3.connect('salary.db')
    cursor = conn.cursor()

    query = "INSERT INTO salary (Name, Role, Salary, Date) VALUES (?, ?, ?,?)"

    try:
      conn.execute(query, (employee_name, role, salary, join_date))
      conn.commit()
    except Exception as e:
      print(e)
    return redirect(url_for('human_resource_main'))
  
  conn = sqlite3.connect('salary.db')
  cursor = conn.cursor()
  show_table_query = "SELECT * FROM salary"

  try:
    cursor.execute(show_table_query)
    rows = cursor.fetchall()
    conn.commit()
  except Exception as e:
    print(e)
  finally:
    conn.close()
  return render_template('human_resource.html', rows=rows)

@app.route('/to_home')
def back_home():
  return render_template('index.html')


  
  
if __name__ == '__main__':
  app.run(debug=True)