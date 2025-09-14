import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="Dishika2005")
mycursor=mydb.cursor()
mycursor.execute("create database if not exists GYM")
mycursor.execute("use GYM")

table1="create table if not exists USERS(U_USERNAME varchar(15),U_PASSWORD varchar(20))"
mycursor.execute(table1)
mydb.commit()

table2="create table if not exists TRAINER(T_ID int primary key,T_NAME varchar(15),T_AGE int,T_SALARY float,T_CITY varchar(10),T_JOINING_DATE varchar(20))"
mycursor.execute(table2)
mydb.commit()

table3="create table if not exists MEMBERS(M_ID int primary key,M_NAME varchar(15),M_AGE int,M_CITY varchar(15),M_JOINING_DATE varchar(20),M_AMT_PAID float)"
mycursor.execute(table3)
mydb.commit()

table4="create table if not exists EQUIPMENTS(E_ID int primary key,E_NAME varchar(15),E_QTY int,E_DATE_OF_PURCHASE varchar(20))"
mycursor.execute(table4)
mydb.commit()

while True:
    print('WELCOME TO THE GYM!!')
    print('')
    print('TO LOGIN PRESS                      :1')
    print('TO CREATE A NEW ACCOUNT PRESS       :2')
    print('TO EXIT PRESS                       :3')
    print('')
    c1=int(input('Enter Your Choice'))
    print("********************************************************************************************************************************************************************************************")

    if (c1==1):
        print('')
        print('To Login Kindly Enter Your Username and Password')
        username=input('Enter your username')
        password=input('Enter your password')
        mycursor=mydb.cursor()
        mycursor.execute('select * from USERS')
        data=mycursor.fetchall()
        count=mycursor.rowcount
        for row in data:
            if username in row and password in row:
                print('')
                print('SUCCESSFULLY LOGGED IN!!')
                print('')

                while True:
                    print("********************************************************************************************************************************************************************************************")
                    print('')
                    print('FOR TRAINER DETAILS PRESS        :1')
                    print('FOR MEMBER DETAILS PRESS         :2')
                    print('FOR EQUIPMENT DETAILS PRESS      :3')
                    print('TO EXIT PRESS                    :4')
                    print('')
                    print("********************************************************************************************************************************************************************************************")

                    c2=int(input('Enter Your Choice'))
                    print("********************************************************************************************************************************************************************************************")

                    if (c2==1):
                        while True:
                            print('')
                            print('TO VIEW THE TRAINERS PRESS                    :1')
                            print('TO ADD A NEW TRAINER PRESS                    :2')
                            print('TO UPDATE TRAINER DETAILS PRESS               :3')
                            print('TO DELETE THE RECORD OF A TRAINER PRESS       :4')
                            print('TO EXIT PRESS                                 :5')
                            print('')
                            print("********************************************************************************************************************************************************************************************")
                            
                            c3=int(input('Enter your choice'))

                            if (c3==1):
                                print('')
                                mycursor=mydb.cursor()
                                mycursor.execute('select * from trainer')
                                data=mycursor.fetchall()
                                if data!=[]:
                                    print("(T_ID,T_NAME,T_AGE,T_SALARY,T_CITY,T_JOINING_DATE)")
                                    for row in data:
                                            print(row)
                                else:
                                    print("THERE ARE NO TRAINER RECORDS!!")
                                print("********************************************************************************************************************************************************************************************")
                                    
                            elif (c3==2):
                                t_id=int(input("Enter the Trainer's ID"))
                                t_name=input("Enter the Trainer's name")
                                t_age=int(input("Enter the Trainer's age"))
                                t_salary=float(input("Enter the Trainer's salary"))
                                t_city=input("Enter the Trainer's city")
                                t_joining_date=input("Enter the Trainer's joining date")
                                mycursor=mydb.cursor()
                                insert="insert into TRAINER values({},'{}',{},{},'{}','{}')".format(t_id,t_name,t_age,t_salary,t_city,t_joining_date)
                                mycursor.execute(insert)
                                mydb.commit()
                                print('')
                                print("TRAINER DETAILS SUCCESSFULLY ADDED!!")
                                print('')
                                print("********************************************************************************************************************************************************************************************")

                            elif (c3==3):
                                mycursor=mydb.cursor()
                                ID=int(input("Enter the Trainer's ID whose details are to be updated"))
                                mycursor.execute("select * from trainer")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==ID:
                                        print('')
                                        print("TO UPDATE THE TRAINER'S AGE PRESS         :1")
                                        print("TO UPDATE THE TRAINER'S SALARY PRESS      :2")
                                        print("TO EXIT PRESS                             :3")
                                        print('')
                                        print("********************************************************************************************************************************************************************************************")
                                        c4=int(input("Enter your choice"))

                                        if (c4==1):
                                            mycursor=mydb.cursor()
                                            newage=int(input("Enter the Trainer's updated age"))
                                            update1="update trainer set T_AGE={} where T_ID={}".format(newage,ID)
                                            mycursor.execute(update1)
                                            mydb.commit()
                                            print('')
                                            print("TRAINER'S AGE UPDATED!!")
                                            print('')
                                            print("********************************************************************************************************************************************************************************************")
                                            break

                                        elif (c4==2):
                                            mycursor=mydb.cursor()
                                            newsalary=float(input("Enter the Trainer's updated salary"))
                                            update2="update trainer set T_SALARY={} where T_ID={}".format(newsalary,ID)
                                            mycursor.execute(update2)
                                            mydb.commit()
                                            print('')
                                            print("TRAINER'S SALARY UPDATED!!")
                                            print('')
                                            print("********************************************************************************************************************************************************************************************")
                                            break
                                            
                                        elif (c4==3):
                                            break
                                    
                                        else:
                                            print("Enter a valid choice")
                                else:
                                    print('')
                                    print("TRAINER NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")
    

                            elif (c3==4):
                                mycursor=mydb.cursor()
                                tid=int(input("Enter the Trainer's ID whose record has to be deleted"))
                                mycursor.execute("select * from trainer")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==tid:
                                        mycursor=mydb.cursor()
                                        delete="delete from trainer where T_ID={}".format(tid)
                                        mycursor.execute(delete)
                                        mydb.commit()
                                        print('')
                                        print("RECORD SUCCESSFULLY DELETED!!")
                                        print('')
                                        print("********************************************************************************************************************************************************************************************")
                                        break
                                else:
                                    print('')
                                    print("TRAINER NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")
                                    
                            elif (c3==5):
                                break

                            else:
                                print("Enter a valid choice")
                                

                    elif (c2==2):
                        while True:
                            print('')
                            print('TO VIEW THE MEMBERS PRESS                    :1')
                            print('TO ADD A NEW MEMBER PRESS                    :2')
                            print('TO UPDATE MEMBER DETAILS PRESS               :3')
                            print('TO DELETE THE RECORD OF A MEMBER PRESS       :4')
                            print('TO EXIT PRESS                                :5')
                            print('')
                            print("********************************************************************************************************************************************************************************************")

                            c5=int(input('Enter your choice'))

                            if (c5==1):
                                print('')
                                mycursor=mydb.cursor()
                                mycursor.execute('select * from members')
                                data=mycursor.fetchall()
                                if data!=[]:
                                    print("(M_ID,M_NAME,M_AGE,M_CITY,M_JOINING_DATE,M_AMT_PAID)")
                                    for row in data:
                                            print(row)
                                else:
                                    print("THERE ARE NO MEMBER RECORDS!!")
                                print("********************************************************************************************************************************************************************************************")

                            elif (c5==2):
                                m_id=int(input("Enter the Member's ID"))
                                m_name=input("Enter the Member's name")
                                m_age=int(input("Enter the Member's age"))
                                m_city=input("Enter the Member's city")
                                m_joining_date=input("Enter the Member's joining date")
                                m_amt_paid=float(input("Enter the Amount paid by the Member"))
                                mycursor=mydb.cursor()
                                insert="insert into MEMBERS values({},'{}',{},'{}','{}',{})".format(m_id,m_name,m_age,m_city,m_joining_date,m_amt_paid)
                                mycursor.execute(insert)
                                mydb.commit()
                                print('')
                                print("MEMBER DETAILS SUCCESSFULLY ADDED!!")
                                print('')
                                print("********************************************************************************************************************************************************************************************")

                            elif (c5==3):
                                mycursor=mydb.cursor()
                                ID=int(input("Enter the Member's ID whose details are to be updated"))
                                mycursor.execute("select * from members")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==ID:
                                        print('')
                                        print("TO UPDATE THE MEMBER'S AGE PRESS          :1")
                                        print("TO EXIT PRESS                             :2")
                                        print("********************************************************************************************************************************************************************************************")
                                        c6=int(input("Enter your choice"))

                                        if (c6==1):
                                            mycursor=mydb.cursor()
                                            newage=int(input("Enter the Member's updated age"))
                                            update3="update members set M_AGE={} where M_ID={}".format(newage,ID)
                                            mycursor.execute(update3)
                                            mydb.commit()
                                            print('')
                                            print("MEMBER'S AGE UPDATED!!")
                                            print('')
                                            print("********************************************************************************************************************************************************************************************")
                                            break
                                        
                                        elif (c6==2):
                                            break

                                        else:
                                            print("Enter a valid choice")
                                else:
                                    print('')
                                    print("MEMBER NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")
                                    
                            elif (c5==4):
                                mycursor=mydb.cursor()
                                mid=int(input("Enter the Member's ID whose record has to be deleted"))
                                mycursor.execute("select * from  members")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==mid:
                                        mycursor=mydb.cursor()
                                        delete2="delete from members where M_ID={}".format(mid)
                                        mycursor.execute(delete2)
                                        mydb.commit()
                                        print('')
                                        print("RECORD SUCCESSFULLY DELETED!!")
                                        print('')
                                        print("********************************************************************************************************************************************************************************************")
                                        break
                                else:
                                    print('')
                                    print("MEMBER NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")

                            elif (c5==5):
                                break

                            else:
                                print("Enter a valid choice")
                                

                    elif (c2==3):
                        while True:
                            print('')
                            print('TO VIEW THE EQUIPMENTS PRESS                    :1')
                            print('TO ADD A NEW EQUIPMENT PRESS                    :2')
                            print('TO UPDATE EQUIPMENT DETAILS PRESS               :3')
                            print('TO DELETE THE RECORD OF AN EQUIPMENT PRESS      :4')
                            print('TO EXIT PRESS                                   :5')
                            print('')
                            print("********************************************************************************************************************************************************************************************")
                            
                            c7=int(input('Enter your choice'))

                            if (c7==1):
                                print('')
                                mycursor=mydb.cursor()
                                mycursor.execute('select * from equipments')
                                data=mycursor.fetchall()
                                if data!=[]:
                                    print("(E_ID,E_NAME,E_QTY,E_DATE_OF_PURCHASE)")
                                    for row in data:
                                            print(row)
                                else:
                                    print("THERE ARE NO EQUIPMENT RECORDS!!")
                                print('')
                                print("********************************************************************************************************************************************************************************************")

                            elif (c7==2):
                                e_id=int(input("Enter the Equipment's ID"))
                                e_name=input("Enter the Equipment's name")
                                e_qty=int(input("Enter the Equipment's quantity"))
                                e_date_of_purchase=input("Enter the Equipment's date of purchase")
                                mycursor=mydb.cursor()
                                insert="insert into EQUIPMENTS values({},'{}',{},'{}')".format(e_id,e_name,e_qty,e_date_of_purchase)
                                mycursor.execute(insert)
                                mydb.commit()
                                print('')
                                print("EQUIPMENT DETAILS SUCCESSFULLY ADDED!!")
                                print('')
                                print("********************************************************************************************************************************************************************************************")

                            elif (c7==3):
                                mycursor=mydb.cursor()
                                ID=int(input("Enter the Member's ID whose details are to be updated"))
                                mycursor.execute("select * from equipments")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==ID:
                                        print('')
                                        print("TO UPDATE THE EQUIPMENT'S QUANTITY PRESS         :1")
                                        print("TO EXIT PRESS                                    :2")
                                        print("********************************************************************************************************************************************************************************************")
                                        c8=int(input("Enter your choice"))

                                        if (c8==1):
                                            mycursor=mydb.cursor()
                                            newqty=int(input("Enter the Equipment's updated quantity"))
                                            update4="update equipments set E_QTY={} where E_ID={}".format(newqty,ID)
                                            mycursor.execute(update4)
                                            mydb.commit()
                                            print('')
                                            print("EQUIPMENT'S QUANTITY UPDATED!!")
                                            print('')
                                            print("********************************************************************************************************************************************************************************************")
                                            break
                                        
                                        elif (c8==2):
                                            break

                                        else:
                                            print("Enter a valid choice")
                                else:
                                    print('')
                                    print("EQUIPMENT NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")

                            elif (c7==4):
                                mycursor=mydb.cursor()
                                eid=int(input("Enter the Equipment's ID whose record has to be deleted"))
                                mycursor.execute("select * from equipments")
                                data=mycursor.fetchall()
                                for row in data:
                                    if row[0]==eid:
                                        mycursor=mydb.cursor()
                                        delete3="delete from equipments where E_ID={}".format(eid)
                                        mycursor.execute(delete3)
                                        mydb.commit()
                                        print('')
                                        print("RECORD SUCCESSFULLY DELETED!!")
                                        print('')
                                        print("********************************************************************************************************************************************************************************************")
                                        break
                                else:
                                    print('')
                                    print("EQUIPMENT NOT FOUND!!")
                                    print("********************************************************************************************************************************************************************************************")

                            elif (c7==5):
                                break

                            else:
                                print("Enter a valid choice")
                                

                    elif (c2==4):
                        break

                    else:
                        print("Enter a valid choice")

    elif (c1==2):
        print('')
        print('To create your account please enter your user id and password')
        print('')
        mycursor=mydb.cursor()
        u_username=input('Enter your username')
        print('')
        u_password=input('Enter your password')
        print('')
        insert="insert into USERS values('{}','{}')".format(u_username,u_password)
        mycursor.execute(insert)
        mydb.commit()
        print('')
        print("ACCOUNT CREATED!")
        print('')
        print("********************************************************************************************************************************************************************************************")

    elif (c1==3):
        print("THANK YOU!!")
        print("VISIT AGAIN!!")
        break

    else:
        print("Enter a valid choice")
                                
                                
                                

                

                            
