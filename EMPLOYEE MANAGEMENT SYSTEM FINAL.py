import sqlite3
abc=sqlite3.connect("emsystem10.db")
cursor=abc.cursor()
cursor.execute("PRAGMA foreign_keys = ON")


cursor.execute("""
         CREATE TABLE IF NOT EXISTS employee_mgmt_system10 (
         id INTEGER PRIMARY KEY,
         username TEXT UNIQUE NOT NULL,
         password TEXT NOT NULL,
         name TEXT NOT NULL ,
         department TEXT NOT NULL,
         position TEXT NOT NULL,
         contact_number INTEGER NOT NULL,
         aadhar_number INTEGER NOT NULL,
         health_id TEXT NOT NULL,
         date_of_hire TEXT NOT NULL,
         salary INTEGER NOT NULL,
         role TEXT NOT NULL


        );

""")  

cursor.execute("""
         CREATE TABLE IF NOT EXISTS employee_mgmt_system_dailylog10 (
         id INTEGER PRIMARY KEY,
         date TEXT UNIQUE NOT NULL,
         entry_time REAL NOT NULL,
         exit_time REAL NOT NULL ,
         attendance TEXT NOT NULL,
         work_location TEXT NOT NULL,
         overtime_worked REAL NOT NULL,
         daily_task TEXT NOT NULL,
         uid INTEGER NOT NULL,
         FOREIGN KEY(uid) REFERENCES employee_mgmt_system10(id) ON DELETE CASCADE
         
        );

""")  
abc.commit()

def add_details():
    print("WELCOME TO ABC TECH SOLUTION")
    x=input("ENTER YOU ARE AN EMPLOYER OR EMPLOYEE")
    password=input("ENTER EMPLOYER UNIQUE PASSWORD")
    if x=="EMPLOYER" and password=="EMP115":
       
     print("""
          ENTER THE DETAILS BELOW
          .......................
          """)
     u=input("enter username:")
     p=input("enter password:")
     a=input("enter name:")
     d=input("enter department:")
     po=input("enter Position:")
     con=int(input("Enter contact number:"))
     aadh=int(input("enter aadhar number:"))
     h=input("enter health id:")
     dt=input("Enter date of hire:")
     s=int(input("enter salary:"))
     r=input("enter role")
     cursor.execute("""
        INSERT INTO employee_mgmt_system10 (username,password,name,department,position,contact_number,aadhar_number,health_id,date_of_hire,salary,role)
        VALUES (?,?,?,?,?,?,?,?,?,?,?);
        """,(u,p,a,d,po,con,aadh,h,dt,s,r))
     
    else:
       print("only employer can add details")
        

    abc.commit()
    print("user details created")

def add_logdetails():
    print("WELCOME TO ABC TECH SOLUTION")
    x=input("ENTER YOU ARE AN EMPLOYER OR EMPLOYEE")
    if x=="EMPLOYER":
       
     print("""
          ENTER THE DETAILS BELOW
          .......................
          """)
     d=input("enter date:")
     et=float(input("enter entrytime:"))
     ext=float(input("enter exittime:"))
     att=input("enter attendence:")
     wl=input("enter worklocation:")
     ot=float(input("enter overtimeworked:"))
     dt=input("enter dailytaskstatus:")
     uid=int(input("enter id mumber"))
     
     cursor.execute("""
        INSERT INTO employee_mgmt_system_dailylog10 (date,entry_time,exit_time,attendance,work_location,overtime_worked,daily_task,uid)
        VALUES (?,?,?,?,?,?,?,?);
        """,(d,et,ext,att,wl,ot,dt,uid))
     
    else:
       print("only employer can add details")
        

    abc.commit()
    print("user daily_log_details entered")    



def login():
    print("""
          ENTER LOGIN DETAILS
          ...................
          """)
    u=input("enter username:")
    p=input("enter password:")
    cursor.execute("SELECT * FROM employee_mgmt_system10 WHERE username=? AND password=?",(u,p))
    x=cursor.fetchone()
    

    if x:
        print("hello",x[1])
        if x[11]=="employer":
           print(x[1],x[2],x[3],x[4],x[5])
        else:
           print(x[6],x[7],x[8],x[9],x[10],x[11])   

    else:
        print("invalid username or password") 


def view_dailylog():
    cursor.execute("SELECT * FROM employee_mgmt_system_dailylog10")
       

for i in cursor.fetchall():
    print(i)
            




def delete():
     print("WELCOME TO ABC TECH SOLUTION")
     x=input("ENTER YOU ARE AN EMPLOYER OR EMPLOYEE")
     if x=="EMPLOYER":
      z=int(input("enter id number to delete"))
      cursor.execute("DELETE FROM employee_mgmt_system10 WHERE ID=?",(z,))   
     else:
        print("ONLY EMPLOYER CAN DELETE DETAILS") 
abc.commit()    

def update():
   print("WELCOME TO ABC TECH SOLUTION")
   xy=input("ENTER YOU ARE AN EMPLOYER OR EMPLOYEE")
   if xy=="EMPLOYER":
        print("""
         WELCOME TO ABC TECH SOLUTION
         TO UPDATE PLEASE SEE BELOW OPTION.........
         1=TO UPDATE USERNAME
         2=TO UPDATE PASSWORD
         3=TO UPDATE NAME
         4=TO UPDATE DEPARTMENT
         5=TO UPDATE POSITION
         6=TO UPDATE CONTACT NUMBER
         7=TO UPDATE SALARY
         
        """)
        x=int(input("enter the number"))
        y=int(input("enter id number to update"))
   
        if x==1:
         z=input("enter new username")
         cursor.execute("UPDATE employee_mgmt_system10 SET username=? WHERE id=?",(z,y))
         abc.commit()
         print("username updated successfully")
        elif x==2:
      
         z=input("enter new password")
         cursor.execute("UPDATE employee_mgmt_system10 SET password=? WHERE id=?",(z,y))
         abc.commit()
         print("password updated successfully")
        elif x==3:
      
         z=input("enter new name")
         cursor.execute("UPDATE employee_mgmt_system10 SET name=? WHERE id=?",(z,y))
         abc.commit()
         print("name updated successfully")
        elif x==4:
      
         z=input("enter new department")
         cursor.execute("UPDATE employee_mgmt_system10 SET department=? WHERE id=?",(z,y))
         abc.commit()
         print("department updated successfully")
        elif x==5:
      
         z=input("enter new position")
         cursor.execute("UPDATE employee_mgmt_system10 SET position=? WHERE id=?",(z,y))
         abc.commit()
         print("position updated successfully")
        elif x==6:
      
         z=input("enter new contact number")
         cursor.execute("UPDATE employee_mgmt_system10 SET contact_number=? WHERE id=?",(z,y))
         abc.commit()
         print("contact updated successfully")
        elif x==7:
      
         z=input("enter new salary")
         cursor.execute("UPDATE employee_mgmt_system10 SET salary=? WHERE id=?",(z,y))
         abc.commit()
         print("salary updated successfully") 
        elif x==8:   
         z=input("enter new role")  
         cursor.execute("UPDATE employee_mgmt_system10 SET role=? WHERE id=?",(z,y))
         abc.commit()
         print("role updated successfully") 
        else:
         print("invalid option")  
   else:
      print("ONLY EMPLOYER CAN UPDATE DETAILS")
           
                                                                                            


 



while True:
   print("""
        WELCOME TO ABC TECH SOLUTIONS
        .............................
        """) 
   print("1=Add details")
   print("2=view details")
   print("3=delete details")
   print("4=update details")
   print("5=daily log details")
   print("6=view log details")
   print("7=exit")
   y=int(input("enter your choice"))
   if y==1:
      add_details()
   elif y==2:
      login()
   elif y==3:
      delete()  
   elif y==4:
      update()
   elif y==5:
      add_logdetails()     
   elif y==6:
      view_dailylog()  
   elif y==7:
      break
   else:
      print("invalid")     

