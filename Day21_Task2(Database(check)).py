import pymysql as p
db = p.connect(
    host="localhost",
    user="root",
    password="1234",
    database="bunny"
    )
print("Database Connected")
c = db.cursor()

#Registration table
'''
try:
    c.execute('create table registration(username varchar(30),password int,mailid varchar(35),phnumber bigint)')
    print("Table Created")
    db.close()
except Exception as e:
    print("Table is Already Created in this Name")
    db.close()
'''
#Login table
'''
try:
    c.execute('create table logindata(username varchar(30),password int)')
    print("Table Created")
    db.close()
except Exception as e:
    print("Table is Already Created in this Name")
    db.close()
'''

'''
name = input("Enter the Username : ")
pwd = int(input("Enter the Password (In Numbers) : "))
mail = input("Enter the Mail id : ")
ph = int(input("Enter The Phone Number (Eg:790xxxxx63) :"))

try :
    c.execute("Insert into registration values('%s','%d','%s','%d')"%(name,pwd,mail,ph))
    db.commit()
    db.close()
    print("Data is inserted")
except Exception as e:
    db.rollback()
    db.close()
    print("Data Not Inserted")
'''
name = input("Enter the Username : ")
pwd = int(input("Enter the Password (In Numbers) : "))

try:
    c.execute("select * from registration where username='%s' and password='%d'"%(name,pwd))
    r = c.fetchone()
    if r:
        print("Logged In Successfull !!")
        print(f"Hello {name} !! Welcome to Our Page")
    else:
        print("Username / Password Not Found")
    db.close()
    
except Exception as e:
    db.rollback()
    db.close()
    print(e)
    










