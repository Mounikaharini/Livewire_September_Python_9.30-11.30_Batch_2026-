import pymysql as p
db = p.connect(
    host="localhost",
    user="root",
    password="1234",
    database="bunny"
    )
print("Database Connected")
c = db.cursor()

#Table Creation
def createTable(c,db):
    try:
        c.execute('create table logindata(username varchar(30),password int)')
        print("Table Created")
        db.close()
    except Exception as e:
        print("Table is Already Created in this Name")
        db.close()

#Insert Data
def insertData(c,db):
    u = input("Enter Username : ")
    p = int(input("Enter Password : "))
    try :
        c.execute("Insert into logindata values('%s','%d')"%(u,p))
        db.commit()
        db.close()
        print("Data is inserted")
    except Exception as e:
        db.rollback()
        db.close()
        print("Data Not Inserted")

#read Data
def readData(c,db):
    c.execute("select * from logindata")
    data = c.fetchall()
    #print(data)
    for i in data:
        print("Username :",i[0])
        print("Password :",i[1])
    db.close()


#update Data
def updateData(c,db):
    try:
        c.execute('update logindata set password=123444445 where username="M@gmail.com"')
        db.commit()
        db.close()
        print("Data Updated")
    except Exception as e:
        db.rollback()
        db.close()
        print("Data Not Updated")

#Delete Data
def deleteData(c,db):
    try:
        c.execute('delete from logindata where username="H@gmail.com"')
        db.commit()
        db.close()
        print("Data Deleted")
    except Exception as e:
        db.rollback()
        db.close()
        print("Data Not Deleted")
        print(e)



