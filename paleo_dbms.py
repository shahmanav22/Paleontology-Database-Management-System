import mysql.connector

# Connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",       # change if your username differs
    password="admin",  # change to your MySQL password
    database="paleodb"
)

mycursor = mydb.cursor()

print("*** PALEONTOLOGY DATABASE ***")

while True:
    print("\n--- MENU ---")
    print("1. Add Fossil")
    print("2. Add Paleontologist")
    print("3. View Fossils")
    print("4. View Paleontologists")
    print("5. Search Fossils by Age Period")
    print("6. Search Paleontologists by Specialty")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        name = input("Fossil name: ")
        species = input("Species: ")
        age_period = input("Age period: ")
        year = int(input("Discovery year: "))

        sql = "INSERT INTO fossils (name, species, age_period, discovery_year) VALUES (%s,%s,%s,%s)"
        mycursor.execute(sql, (name, species, age_period, year))
        mydb.commit()
        print("✅ Fossil added.")

    elif ch == 2:
        name = input("Paleontologist name: ")
        specialty = input("Specialty: ")
        contribution = input("Contribution: ")

        sql = "INSERT INTO paleontologists (name, specialty, contribution) VALUES (%s,%s,%s)"
        mycursor.execute(sql, (name, specialty, contribution))
        mydb.commit()
        print("✅ Paleontologist added.")

    elif ch == 3:
        mycursor.execute("SELECT * FROM fossils")
        for row in mycursor.fetchall():
            print(row)

    elif ch == 4:
        mycursor.execute("SELECT * FROM paleontologists")
        for row in mycursor.fetchall():
            print(row)

    elif ch == 5:
        age = input("Enter Age Period: ")
        mycursor.execute("SELECT * FROM fossils WHERE age_period = %s", (age,))
        for row in mycursor.fetchall():
            print(row)

    elif ch == 6:
        specialty = input("Enter Specialty: ")
        mycursor.execute("SELECT * FROM paleontologists WHERE specialty = %s", (specialty,))
        for row in mycursor.fetchall():
            print(row)

    elif ch == 7:
        print("Exiting...")
        break

    else:
        print("❌ Invalid choice!")
