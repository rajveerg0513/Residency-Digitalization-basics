    #LIVINGSPACE

import mysql.connector

def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="RAJVEER@123",
        database="LIVINGSPACE"
    )

def login():
    print(" *************** RESIDENTIAL SYSTEM LOGIN ***************   ")

    u_id = input("Enter User ID: ")
    u_pass = input("Enter Password: ")

    conn = create_connection()
    cursor = conn.cursor()

    querry = "SELECT belongsto, residence_no FROM user_det WHERE u_id = %s AND password = %s"    
  
    cursor.execute(querry, (u_id, u_pass))
    result = cursor.fetchone()
    
    conn.close()

    if result:
        role = result[0]    
        user_context = result[1]
        print(f"Login Successful! Welcome, {role}")
        return role, user_context, u_id
    else:
        print(" ! Login Failed. Invalid Username or Password")
        return None, None

#DASHBOARDS

def manager_dashboard():
    while True:
        print("--------------- MANAGER DASHBOARD ---------------")
        print("1 - Add New User (Resident/Guard/Employee)")
        print("2 - Deploy Security Guard")
        print("3 - (See/Post) Community Message")
        print("4 - View All Visitor Logs ")
        print("5 - Check Revenue through services")
        print("6 - Remove User (Resident?Guard?Employee)")
        print("7 - To See All Records Of Data")
        print("8 - Logout")
        
        choice = input("Select: ")
        
        if choice == '1':
            print("********** ADDING USER **********")
            #Addition of data
            print("Press 1 to Add Resident")
            print("Press 2 to Add Guard")
            print("Press 3 to Add Emloyee")
            chose = input("Select: ")
            if chose == '1':
                u_id = int(input("Enter The User ID:"))
                u_name = input("New User's Name: ")
                u_pass = input("New Password: ")
                u_role = 'Resident'
                u_residence = input("Linked ID (Flat No or Emp ID or S Code): ")
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("INSERT into user_det (u_id, user_name, belongsto, password, residence_no) VALUES (%s, %s, %s, %s,%s)",
                               (u_id, u_name, u_pass, u_role, u_residence))
                conn.commit()
                conn.close()
                print("User created successfully.")


            elif chose == '2':
                s_code = int(input("Enter the Guard's code: "))
                s_name = input("Enter the Guard's Name: ")
                shift = input("Enter Guard's Shift Timings: ")
                deploc = input("Enter Deploy Location: ")
                u_id = int(input("Enter User ID: "))
                u_pass = input("Enter new password:")
                conn = create_connection()
                cursor = conn.cursor()
                querry = "INSERT INTO security_det(s_code, s_name, work_time, deploc) VALUES (%s, %s, %s, %s)"
                cursor.execute(querry,(s_code,s_name,shift,deploc))
                
                conn.commit()

                querry2 = "INsert into user_det values(%s,%s,%s,%s,%s)"
                cursor.execute(querry2, (u_id, s_name, "Guard", u_pass,000))
                conn.commit()
                conn.close()
                print("Added New Guard")


            elif chose == '3':
                emp_id = int(input("Enter Employee's is: "))
                emp_name = input("Enter the Employee's Name: ")
                worktime = input("Enter the work hours: ")
                u_id = int(input("Enter User ID: "))
                u_pass = input("Enter Employee's Pass: ")
                
            
                conn = create_connection()
                cursor = conn.cursor()
                querry = "INSERT INTO employee_det VALUES (%s,%s,%s)"
                cursor.execute(querry, (emp_id, emp_name, worktime))
                conn.commit()
                querry1 = "INsert into user_det values(%s,%s,%s,%s,%s)"
                cursor.execute(querry1, (u_id,emp_name,"Employee",u_pass,000))
                conn.commit()
                conn.close()
                print("Employee Added Succesfully")

        elif choice == '2':
            # Security Deployment
            print("********** DEPLOYING SECURITY **********")
            scode = int(input("Enter the security code: "))
            loc = input("Deployment Location: ")
            shift = input("Shift Time: ")
            
            conn = create_connection()  
            cursor = conn.cursor()
            querry = "UPDATE security_det SET deploc = '%s', work_time = '%s' where s_code = %s"%(loc, shift, scode)
            cursor.execute(querry)
            conn.commit()
            conn.close()
            print("Guard deployed.")

        elif choice == '3':
            #community messages
            print("********** COMMUNITY MESSAGES **********")
            
            print("Press 1 to see previous community messages")
            print("Press 2 to write a new community message")
            choose = input("Enter your choice: ")
            if choose == '1':
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("select * from community order by sent_on desc")
                for i in cursor:
                    print(i[0], "-","sent by:", i[1], "sent on:", i[2])
                conn.close()
                
            if choose == '2':
                conn = create_connection()
                cursor = conn.cursor()
                msg = input("Enter the message to be sent: ")
                sentby = 'Manager'
                senton = input("Message is sent on? (Enter in YYYY-MM-DD HH-MM-SS form): ")
                querry = "INSERT INTO community Values(%s,%s,%s)"
                cursor.execute(querry,(msg,sentby,senton))
                conn.commit()
                conn.close()
                print("Succesfully Sent The Data:")

        elif choice == '4':
            #visitor logs
            print("--------------------Viewing Visitor Logs--------------------")
            conn = create_connection()
            cursor = conn.cursor()
            querry = "Select * from visitr_entries order by exit_time desc"
            cursor.execute(querry)
            for i in cursor:
                print("Name:", i[0], "Entry id:", i[1], "Entry time:", i[3], "Exit time:", i[4], "Visiting flat:", i[5],)
                print("Reason:", i[2])
            conn.close()

        elif choice == '5':
            #Revenue
            print("-------------------- Viewing Revenue --------------------")
            print("Press 1 to See Total Revenue from all sources")
            print("Press 2 to see Maintainence Paid")
            ask = input("Enter you choice:")
            if ask == '1':
                conn = create_connection()
                cursor = conn.cursor()
                ("***************Showing Total Revenue From All Sources***************")
                querry = "select revenue_type, sum(amount) from society_rev group by revenue_type"
                cursor.execute(querry)
                for i in cursor:
                    print("Revenue Type: ", i[0], ",","Total Amount: ", i[1])
                conn.close()

                    
            elif ask == '2':
                conn = create_connection()
                cursor = conn.cursor()
                ("***************Showing Maintainence Paid***************")
                querry = "select revenue_from, amount from society_rev where revenue_type = 'Maintainence' "
                cursor.execute(querry)
                for i in cursor:
                    print("Maintainence Payer: ", i[0], ',', "Amount: ", i[1])
                    conn.close()

        elif choice == '6':
            print("1. TO Delete User Record")
            print("2. To Delete Security Record")
            print("3. To Delete Employee Record")
            ch = input("Enter your choice:")
            if ch == '1':
                uid = int(input("Enter user id to delete data: "))
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("delete from user_det where u_id = %s", (uid,))
                conn.commit()
                conn.close()
                print("Succesfully Deleted Record")

            elif ch == '2':
                uid = int(input("Enter User ID to delete: "))
                sc = int(input("Enter S code to delete: "))
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Delete from user_det where u_id = %s", (uid,))
                conn.commit()
                cursor.execute("Delete from security_det where s_code = %s", (sc,))
                conn.commit()
                print("Succesfully Deleted Guard's Record")
                conn.close()

            elif ch == '3':
                uid = int(input("Enter User ID to delete: "))
                eid = int(input("Enter Employee ID to delete: "))
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Delete from user_det where u_id = %s", (uid,))
                conn.commit()
                cursor.execute("Delete from employee_det where emp_id = %s", (eid,))
                conn.commit()
                print("Succesfully Deleted Employee's Record")
                conn.close()

        elif choice == '7':
            print("********** VIEWING RECORDS **********")
            print("1. TO See User Record")
            print("2. To See Security Record")
            print("3. See Employee Record")
            ch = input("Enter your choice:")
            if ch == '1':
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Select * from user_det") 
                for i in cursor:
                    print(f"User ID: {i[0]}, User Name: {i[1]}, Role: {i[2]}, Password: {i[3]}, Residence: {i[4]}")
                conn.close()

            elif ch == '2':
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Select * from security_det") 
                for i in cursor:
                    print(f"S code: {i[0]}, Guard: {i[1]}, Workhours: {i[2]}, Deploy location: {i[3]}")
                conn.close()

            elif ch == '3':
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Select * from employee_det") 
                for i in cursor:
                    print(f"Employee ID: {i[0]}, Employee Name: {i[1]}, Workhours: {i[2]}")
                conn.close()

        elif choice == '8':
            print("Logging Out")
            break

def resident_dashboard(flat_number):
    global a
    while True:
        print(f"-------- RESIDENT DASHBOARD (Flat: {flat_number}) --------")
        print("1. View My Visitors")
        print("2. View all Services")
        print("3. Select and Book Service")
        print("4. View Community Messages")
        print("5. View Your Purchase History")
        print("6. Pay Maintainence")
        print("7. Logout")
        
        choice = input("Select: ")
        
        if choice == '1':
            print("********** VIEWING MY VISITORS **********")
            conn = create_connection()
            cursor = conn.cursor()
            querry = "SELECT * FROM visitr_entries WHERE visiting_flat = %s"
            cursor.execute(querry, (flat_number,))
            visitors = cursor.fetchall()
            for v in visitors:
                print(f"Visitor: {v[1]} | Time: {v[3]} | Purpose: {v[2]}")
            conn.close()
            
        elif choice == '2':
           
           conn = create_connection()
           cursor = conn.cursor()
           querry1 = "select * from services_category"
           cursor.execute(querry1)
           for i in cursor:
               print("Service_name: ", i[0], "timings: ", i[1], "emp_id: ", i[2])
            

        elif choice == '3':
            print("********* BOOKING SERVICE **********")
            ask = input("Enter which service you want (see services from option 2): ")
            
            querry = "select catalog, price from services_catalog where service_name = %s"
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute(querry,(ask, ) )
            result = cursor.fetchall()

            for i in result:
                print(f"Product/Service: {i[0]}, Price: {i[1]}")

            s = input("Enter the Product/Service you want: ")
            for i in result:
                if i[0] == s:
                    pr = i[1]

            oid = int(input("Enter order id(flatnoorderno format ex. 100132): "))
            
            querry2 = "Insert into bookings values(%s,%s,%s,%s,%s,%s)"
            cursor.execute(querry2, (s, a[2],pr, "Not Fulfilled",ask,oid))
            conn.commit()

            utild = input("Enter date of Purchase: ")

            querry3 = "Insert into user_history values(%s,%s,%s,%s)"
            cursor.execute(querry3, (s, a[2], pr, utild))
            conn.commit()
            print("Booked your order succesfully!")

            


        elif choice == '4':
            print("********** COMMUNITY **********")
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute("select * from community order by sent_on desc")
            for i in cursor:
                print(i[0], "-","sent by:", i[1], "sent on:", i[2])

     
            
            conn.close()

        elif choice == '5':
            print("********** MY PURCHASE HISTORY **********")
            conn = create_connection()
            cursor = conn.cursor()
            querry = "select * from user_history where u_id = %s"
            cursor.execute(querry, (a[2],))
            result = cursor.fetchall()
            if result:
                for i in result:
                    print (i)
            conn.close()
            
        elif choice == '6':
            ask = input("Do you want to Pay Mainatinence(y/n): ")
            if ask == 'y':
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute("Insert Into society_rev values(%s,%s,%s)", ("Maintainence", a[2], 2500))
                conn.commit()
                conn.close()
                print("Paid Maintainence Succesfully!")

        elif choice == '7':
            print("Logging Out")
            break


def security_dashboard():
    while True:
        print("-------------------- Security Dashboard --------------------")
        print("Press 1 to see updated work instructions/details")
        print("Press 2 to enter visitor entry")
        print("Press 3 to see community message")
        print("Press 4 to LOGOUT")
        choose = input("Enter your choice: ")
        if choose == '1':
            conn = create_connection()
            cursor = conn.cursor()
            querry = "select * from security_det where s_code = %s"
            scode = int(input("Enter you s_code: "))
            cursor.execute(querry, (scode,))
            for i in cursor:
                print("Deploy loc: ", i[3], ',', "Workhours: ", i[2])
            conn.close()
        elif choose == '2':
            print("********** ENTERING INTO VISITOR LOGS ***********")
            conn = create_connection()
            cursor = conn.cursor()
            vn = input("Enter Visitor's Name: ")
            eid = int(input("Give Entry ID: "))
            reason = input("Enter the Reason of Entry: ")
            entryti = input("Enter the time of Entry(YYYY-MM-DD HH:MM:SS format): ")
            exitti = input("Enter the time of Exit(YYYY-MM-DD HH:MM:SS format): ")
            vf = int(input("Enter the visiting flat no: "))
            querry = "insert into visitr_entries values(%s,%s,%s,%s,%s,%s)"
            cursor.execute(querry, (vn,eid,reason,entryti,exitti,vf))
            conn.commit()
            print("Succesfully added visitor log")
            conn.close()

        elif choose == '3':
            print("********** COMMUNITY **********")
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute("select * from community order by sent_on desc")
            for i in cursor:
                print(i[0], "-","sent by:", i[1], "sent on:", i[2])
            conn.close()

        elif choose == '4':
            print("Logging Out")
            break

    
def employee_dashboard():
    while True:
        print("-------------------- Employee Dashboard --------------------")
        print("1. For Bookings and Fulfilment")
        print("2. For Entering the Revenue")
        print("3. To check community messages")
        print("4. To See Your Details")
        print("5. To list new service (prod/type):")
        print("6. To LOGOUT")
          
        choose = input("Enter your choice: ")

        if choose == '1':
            ask = 'y'
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute("Select * from bookings")
            result = cursor.fetchall()
            for i in result:
                print(f"Prod/Service: {i[0]}, User ID {i[1]}, Amount: {i[2]}, Status: {i[3]}, Type: {i[4]}, Order_id{i[5]}")
            while ask == 'y':
                of = int(input("Enter order id to fulfil order: "))
                querry = "Update bookings set fulornot = 'Fulfilled' where order_id = %s"
                cursor.execute(querry, (of,))
                conn.commit()
                print("Updated Status")
                ask = input("Do you want to update more orders?(y/n): ")
                conn.close()

        elif choose == '2':
            print("********** ENTERING REVENUE **********")
            ecode = int(input("Enter your Employee code: "))
            ask = 'y'
            while ask == 'y':
                rt = input("Enter the revenue type: ")
                amt = int(input("Enter the amount:"))
                querry = "Insert into society_rev values(%s,%s,%s)"
                conn = create_connection()
                cursor = conn.cursor()
                cursor.execute(querry, (rt,ecode,amt))
                conn.commit()
                print("Succesfully Added Revenue Record")
                ask = input("Do you want to add more(y/n): ")
                conn.close()

        elif choose == '3':
            print("********** COMMUNITY **********")
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute("select * from community order by sent_on desc")
            for i in cursor:
                print(i[0], "-","sent by:", i[1], "sent on:", i[2])
            conn.close()

        elif choose == '4':
            
            a = int(input("Enter your Employee code: "))
            querry = "Select * from employee_det where emp_id = %s"
            conn = create_connection()
            cursor = conn.cursor()
            cursor.execute(querry, (a,))
            for i in cursor:
                print(f"Employee ID: {i[0]}, Employee Name: {i[1]}, Workhours: {i[2]}")
            conn.close()

        elif choose == '5':
            print("********** COMMUNITY SERVICES AND PRODUCTS **********")
            print("1. See All Service categories Available")
            print("2. See catalog")
            print("3. Add New Service")
            print("4. Add new peoduct/service in catalog")
            ask = input("Enter your choice: ")
            if ask ==  '1':
                conn = create_connection()
                cursor = conn.cursor()
                querry1 = "select * from services_category"
                cursor.execute(querry1)
                for i in cursor:
                    print("Service_name: ", i[0], "timings: ", i[1], "emp_id: ", i[2])

            elif ask == '2':
                conn = create_connection()
                cursor = conn.cursor()
                querry1 = "select * from services_catalog"
                cursor.execute(querry1)
                for i in cursor:
                    print("Service_name: ", i[0], "Product/Service: ", i[1], "Price: ", i[2])

            elif ask =='3':
                ch = 'y'
                while ch == 'y':
                    conn = create_connection()
                    cursor = conn.cursor()
                    service_name = input("Enter the service name: ")
                    timings = input("Enter the timings: ")
                    emp_id = int(input("Enter Your Employee ID: "))
                    querry = "Insert into services_category(service_name, timings, emp_id) values(%s, %s, %s)"
                    cursor.execute(querry, (service_name, timings, emp_id))
                    conn.commit()
                    print("Succesfully added New Service Type!")
                    ch = input("Do you want to add more services?(y/n): ")

            elif ask == '4':
                ch = 'y'
                while ch == 'y':
                    conn = create_connection()
                    cursor = conn.cursor()
                    st = input("Enter Service name: ")
                    cat = input("Enter Product/Service name: ")
                    pr = int(input("Enter Price: "))
                    querry = "Insert into services_catalog values(%s, %s,%s)"
                    cursor.execute(querry, (st, cat, pr))
                    conn.commit()
                    conn.close()
                    ch = input("Do you want to add more?(y/n): ")
        elif choose == '6':
            break
                    
                
a = login()

#Main System
if a[0] == 'Manager':
    manager_dashboard()

elif a[0] == 'Resident':
    resident_dashboard(a[1])

elif a[0] == 'Guard':
    security_dashboard()

elif a[0] == 'Employee':
    employee_dashboard()
                
                
            
        
        
    






