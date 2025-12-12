#project on fee payment
import os #to delete and rename files
import pickle #to work with binary files

# defining functions 
def add(): #funtion to add values
    fh=open("stud.dat","ab")
    flag = 'y'
    while True:
        rollno= input('enter rollno: ')
        name=input("enter name: ")
        fee= input('enter amount: ')
        if int(fee) > 3000: #condition restricting adding of fees more the max value
            print('Invalid entry')
            add() #calls function again for a valid input
            break
        d={"rollno":rollno,"name":name,"fee":fee}
        pickle.dump(d,fh)
        flag = input('Do you want to add more records?[y/n]: ')
        print('----------\n')
        fh.flush()
        if flag != 'y':
            break #breaks infintle loop and option menu loop gets executed
    fh.close()

def show(): #function which loads all the entries till EOF
    fh=open("stud.dat","rb")
    try:
        while True:
            d = pickle.load(fh)
            print('rollno: ',d['rollno'])
            print('name: ',d['name'])
            print('fee: ',d['fee'],'\n')
    except:
        pass
    print('----------\n')
    fh.close()

def search(): #function which retrives values of given rollno
    fh=open("stud.dat","rb")
    rollno=input("enter rollno to be searched: ")
    flag = 0 #flag to check if record exists
    try:
        while True: #loads till EOF
            d=pickle.load(fh)
            if d["rollno"]==rollno: #displays if rollno is found
                flag = 1 #flag is updated if condition satisfies
                print("Rollno: ",d["rollno"])
                print("Name: ",d["name"])
                print("Fee: ",d["fee"])
                print('----------\n')
                break
    except:
        pass
    if flag == 0: #executes if flag is not updated
        print('record not found.')
    print('----------\n')
    fh.close()

def modify_name(): #modifies name wrt roll no
    fh = open('stud.dat','rb+')
    rollno = input('enter roll number: ')
    flag = 0
    try:
        while True:
            pos = fh.tell() #stores pointer location
            d = pickle.load(fh)
            if d['rollno']==rollno:
                new_name=input('enter new name: ')
                d['name'] = new_name
                fh.seek(pos) #set pointer location where rollno was found 
                pickle.dump(d,fh)
                flag = 1
    except:
        fh.close()
    if flag == 0:
            print('record not found')
    print('----------\n')

def delete(): #deletes an entry
    fh=open("stud.dat","rb")
    f1=open("studcopy.dat","wb") #creates a temp file
    rollno1=input("enter rollno: ")
    flag=0
    try:
        while True:
            d=pickle.load(fh)
            if d["rollno"]!=rollno1: #executed if entrys are other than of which to be deleted
                pickle.dump(d,f1) #dumps all entries except the entry to be deleted to temp file
            else:
                flag=1
    except:
            pass
    fh.close()
    f1.close()
    if flag==0:
            print("record not found")
            os.remove('studcopy.dat')
    else:
        os.remove("stud.dat") #removes old file
        os.rename('studcopy.dat','stud.dat') #make temp file to permenant 
    print('----------\n')

def deleteall():
    os.remove('stud.dat')
    fh = open('stud.dat','ab')
    fh.close()
    
def feepay(): #function to update fee
    fh = open('stud.dat','rb+')
    flag = 0
    rollno = input('enter roll number: ')
    try:
        while True:
            pos = fh.tell()
            d = pickle.load(fh)
            if d['rollno']==rollno:
                flag = 1
                if d["fee"]=='3000': #let user know there are no dues 
                    print("full payment done you need not to pay money")
                else:
                    feepay=input("enter amount to be paid: ")
                    total=int(d["fee"])+int(feepay) #adds the new amount 
                    if total>3000:
                        print("please check the amount") #check if amount is more than that of fee
                        feepay()
                    else:
                        fh.seek(pos)
                        d["fee"]=str(total)
                        pickle.dump(d,fh)
                        print('Rs',feepay,'is added.')
                        break
    except:
            pass
    if flag == 0:
        print('record not found')
    print('----------\n')
    fh.close()

def feebalance(): #checks dues of an entry
    fh=open("stud.dat","rb")
    rollno=input("enter rollno to be searched: ")
    flag=0
    try:
        while True:
            d=pickle.load(fh)
            if d["rollno"]==rollno:
                flag=1
                print("fee to be paid=",3000-int(d["fee"])) #print the due ie, total fee - already paid
    except:
        pass
    fh.close()
    if flag==0:
        print("record not found")
    print('----------\n')

#While loop which loops infinitly until ch value sets to 8
while True: #prints all options available to user
    print("1)Enter record")
    print("2)Show all records")
    print("3)Search")
    print("4)Change Name")
    print("5)Pay fee")
    print("6)View Dues")
    print("7)Delete record")
    print("8)EXIT")
    print("9)DELETEALL")
    print('----------\n')
    ch=int(input("enter your choice: "))

    #if elif block which calls function corresponding to ch value entered
    if ch==1:
        add()
    elif ch==2:
        show()
    elif ch==3:
        search()
    elif ch==4:
        modify_name()
    elif ch==5:
        feepay()
    elif ch==6:
        feebalance()
    elif ch==7:
        delete()
    elif ch==8:
        print('\n----------\n')
        break
    elif ch==9:
        deleteall()
        
    else: #loop gets executed again if user inputs an invalid option
        print("please enter value between 1-8")


    
        

        
    



    
    
    
    
    
    
                
        
                                        
              
      
         
                                
                       
                 
             
        
                               
                                  
                 

                  
               
