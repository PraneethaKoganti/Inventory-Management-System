from tkinter import *
from PIL import Image, ImageTk # type: ignore
from tkinter import messagebox
import sqlite3
import os
class Login_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+110+80")
        self.root.title("Login System | Praneetha Koganti")
        self.root.config(bg="#fafafa")
        
        #=======images=========
        self.phone_image = ImageTk.PhotoImage(file="images/phone.png")
        self.lbl_Phone_image = Label(self.root, image=self.phone_image, bd=0).place(x=200, y=50)

        # ======= Login Frame ======
        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=650, y=90, width=350, height=460)

        title = Label(login_frame, text="Login System", font=("Elephant", 20, "bold"), bg="white").place(x=60, y=30)

        lbl_user=Label(login_frame, text="Employee ID", font=("Andalus", 12), bg="white",fg="#767171").place(x=40, y=100)
        self.username=StringVar()
        self.password=StringVar()
        txt_username=Entry(login_frame,textvariable=self.username,font=("times new roman",15),bg="#ECECEC",fg="white").place(x=40, y=100)

        lbl_user=Label(login_frame, text="Password", font=("Andalus", 12), bg="white",fg="#767171").place(x=40, y=180)
        txt_pass=Entry(login_frame,textvariable=self.password,show="*", font=("times new roman",12), bg="#f0f0f0",fg="white").place(x=40, y=100)
        
        btn_login=Button(login_frame,command=self.login,text="Log In", font=("Arial Rounded MT Bold",14,"bold"),bg="#007acc", fg="white").place(x=100, y=280, width=150, height=40)

        hr=Label(login_frame,bg="lightgray").place(x=50,y=250,height=2)
        or_=Label(login_frame,text="OR",bg="white",fg="lightgray",font=("times new roman",15,"bold"))

        
        btn_forget=Button(login_frame,text="Forget Password?",command=self.forget_window,font=("times new roman",12), bg="white",fg="#767171").place(x=40, y=180)

        #=========Frame2===========
        register_frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        register_frame.place(x=650,y=350,height=60)

        lbl_reg=Label(register_frame,text="SUBSCRIBE | LIKE | SHARE",font=("times new roman",13),bg="white",fg="#767171").place(x=40, y=180)

        # ===== Animation Images =====
        self.im1 = ImageTk.PhotoImage(file="images/im1.png")
        self.im2 = ImageTk.PhotoImage(file="images/im2.png")
        self.im3 = ImageTk.PhotoImage(file="images/im3.png")


        self.lbl_change_image = Label(self.root, bg="white")
        self.lbl_change_image.place(x=367, y=153, width=240, height=428)

        self.animate()
#===================ALL FUNCTIONS=====================

    def animate(self):
        self.im=self.im1
        self.im1=self.im2
        self.im2=self.im3
        self.im3=self.im
        self.lbl_change_image.config(image=self.im)
        self.ibl_change_image.after(2000,self.animate)


        

    def login(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.employee_id.get() == "" or self.password.get() == "":
                messagebox.showerror('Error', "All fields are required", parent=self.root)
            else:
                cur.execute("SELECT utype from employee where eid=? AND pass=?", (self.employee_id.get(), self.password.get()))
                user = cur.fetchone()
                if user==None:
                    messagebox.showerror('Error', "Invalid Employee ID or Password", parent=self.root)
                else:
                    #print(user)
                    if user=="Admin":
                       self.root.destroy()
                       os.system("python dashboard.py")  
                    else:
                        self.root.destroy()
                        os.system("python billing.py") 

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
    def forget_window(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.employee_id.get()=="":
               messagebox.showerror('Error',"Employee_ID must be required",parent=self.root)
            else:
                cur.execute("SELECT email from employee where eid=? AND pass=?", (self.employee_id.get(),()))
                email=cur.fetchone()
                if email==None:
                    messagebox.showerror('Error', "Invalid Employee ID,try again", parent=self.root)
                else:
                    #======Forget Window======
                    self.var_otp=StringVar()
                    self.var_pass=StringVar()
                    self.var_conf_pass=StringVar()
                    #call send_email_function()
                    self.forget_win=Toplevel(self.root)
                    self.forget_win.title('RESET PASSWORD')
                    self.forget_win.geometry('400X350+500+100')
                    self.forget_win.focus_force()

                    title=Label(self.forget_win,text='reset Password',font=('goudy old style',15,'bold'),bg="#3f51b5",fg="whie").pack(side=TOP,fill=x)
                    lbl_reset=Label(self.forget_win,text="Enter OTP sent on registered Email",font=("times new roman",12).place(x=40, y=180))
                    txt_reset=Entry(self.forget_win,textvariable=self.var_otp,font=("times new roman",12),bg='lightyellow').place(x=40, y=180,height=30)
                    self.btn_reset=Button(self.forget_win,text="SUBMIT",font=("times new roman",12),bg='lightblue')
                    self.btn_reset.place(x=280, y=100,width=100,height=30)
                    
                    lbl_new_pass=Label(self.forget_win,text='New Password',font=('times new roman',15,)).place(x=20,y=160)
                    txt_new_pass=Entry(self.forget_win,textvariable=self.var_new_pass,font=("times new roman",12),bg='lightyellow').place(x=40, y=190,height=30)

                    
                    lbl_c_pass=Label(self.forget_win,text='Confirm Password',font=('times new roman',15)).place(x=20,y=225)
                    txt_c_pass=Entry(self.forget_win,textvariable=self.var_conf_pass,font=("times new roman",12),bg='lightyellow').place(x=40, y=255,height=30)

                    self.btn_update=Button(self.forget_win,text="update",state=DISABLED,font=("times new roman",12),bg='lightblue')
                    self.btn_update.place(x=150,y=300,width=100,height=30)
                    
                    
                    
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            


if __name__ == "__main__":
    root = Tk()
    obj = Login_System(root)
    root.mainloop()
