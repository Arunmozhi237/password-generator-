from tkinter import *
from tkinter import messagebox
import random as r
import json as jn



#searchh
def find():
    website=weben.get()
    try :
        with open("data.json",mode="r") as data_file:
            data=jn.load(data_file)

    except:
        messagebox.showinfo(title="oops",message="file does't exit")            
    

    else:
        if website in data:
            email=data[website]["email"]
            password=data[website]["password"]
            messagebox.showinfo(title="founded",message=f"your emial is {email} \n your password is {password}")
        
        else:
            messagebox.showinfo(title="oops",message=f"this website {website} not in the file " )



#save data
def save():
    website=weben.get()
    email=emailen.get()
    password=passen.get()

    new_data={website:
              {"email":email,"password":password}
                 }



    if len(website) ==0 or len(password)==0 :
        messagebox.showinfo(title="oops",message="you leave it as empty")
    else:
        OK=messagebox.askokcancel(title=website,message=f"these are the data's {website} and {email} and {password} is it OK for you?? ")
        if OK:
            try:
              with open("data.json",mode="r") as data_file:
                    
                   
        

                    data=jn.load(data_file) 
                
                

            except FileNotFoundError:
                with open("data.json",mode="w") as data_file:
                    jn.dump(obj=data,fp=data_file)
                    
                
            else:
                data.update(new_data)

                with open("data.json","w") as data_file:
                
                 jn.dump(obj=data,fp=data_file,indent=5)

            finally:
                weben.delete(0,END)
                passen.delete(0,END)




#generate password
def generate():
    lett=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    num=['1','2','3','4','5','6','7','8','9','0']
    sym=['!','@','$','%','&']

    lettno=r.randint(8,10)
    numno=r.randint(2,4)
    symno=r.randint(2,4)

    word=""


    for i in range(lettno):
        word+=r.choice(lett)

    for j in range(numno):
        word+=r.choice(num)

    for k in range(symno):
        word+=r.choice(sym)

    lst=[x for x in word]
    r.shuffle(lst)

    password="".join(lst)

    passen.insert(0,string=password)





window=Tk()
window.title("password")
window.config(padx=50,pady=50)







#labels
web_l=Label(text="website")
web_l.grid(column=0,row=0)
email_l=Label(text="email")
email_l.grid(column=0,row=1)
pass_l=Label(text="password")
pass_l.grid(column=0,row=2)


#entry
weben=Entry(width=35)
weben.grid(column=1,row=0)
weben.focus()
emailen=Entry(width=54)
emailen.grid(column=1,row=1,columnspan=2)
emailen.insert(END,"arunmozhi237@gmail.com")
passen=Entry(width=35)
passen.grid(column=1,row=2)

#button

genbutt=Button(text="generate password",command=generate)
genbutt.grid(column=2,row=2)
addbutt=Button(text="add",width=45,command=save)
addbutt.grid(column=1,row=3,columnspan=2)
searchbutt=Button(text="search",width=15,command=find)
searchbutt.grid(column=2,row=0)








window.mainloop()