import sqlite3

# connect to sqlite3
connection = sqlite3.connect("students.db")

# create a cursor object to create table, insert records
cursor = connection.cursor()

# create the table
table_info = """
    CREATE TABLE students(
        name VARCHAR(50),
        class VARCHAR(50),
        section VARCHAR(50),
        marks INT
    )
"""
cursor.execute("DROP TABLE IF EXISTS students")
cursor.execute(table_info)

# Insertinf the records into table
cursor.execute('''INSERT INTO students VALUES('Alice', 'Data Science', 'A', 90)''')
cursor.execute('''INSERT INTO students VALUES('Bob', 'Data Science', 'B', 98)''')
cursor.execute('''INSERT INTO students VALUES('Mukesh', 'AI', 'A', 96)''')
cursor.execute('''INSERT INTO students VALUES('Ram', 'DEVOPS', 'B', 88)''')
cursor.execute('''INSERT INTO students VALUES('Karan', 'AI', 'A', 97)''')

# Displaying all the records
print("The inserted records are:")
data = cursor.execute('''SELECT * FROM students''')
for row in data:
    print(row)

# Commit the changes
connection.commit()
connection.close()
