import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title=('一个简易计算器')
root.resizable(False,False)

var_text=tk.StringVar()
entry=tk.Label(
    root,
    textvariable=var_text,
    font=("Arial",20),
    anchor="e",
    bg="#f5f5f5",
    fg="#000000",
    width=18,
    height=2
)
entry.grid(row=0,column=0,columnspan=4,padx=5,pady=5)

def append_content(text):
    current=var_text.get()

    if current=="" and text in ["*","/"]:
        return
    
    if current[-1:] in ["=","-","*","/"] and text in ["=","-","*","/"]:
        return
    
    if current=="." and "." in current.split("+-*/")[-1]:
        return
    
    var_text.set(current+text)

def clear_all():
        var_text.set("")

def backspace():
        current=var_text.get()
        var_text.set(current[:-1])

def calculate():
        try:
            expr=var_text.get()
            res=eval(expr)

            if res==int(res):
                res=int(res)

            var_text.set(str(res))
        
        except ZeroDivisionError:
            messagebox.showerror("error","除数不能为0")
            clear_all()

        except:
            messagebox.showerror("error","表达式有误")
            clear_all()
    

btn_list = [
("C", backspace), ("←", clear_all), ("/", lambda:append_content("/")), ("*", lambda:append_content("*")),
("7", lambda:append_content("7")), ("8", lambda:append_content("8")), ("9", lambda:append_content("9")), ("-", lambda:append_content("-")),
("4", lambda:append_content("4")), ("5", lambda:append_content("5")), ("6", lambda:append_content("6")), ("+", lambda:append_content("+")),
("1", lambda:append_content("1")), ("2", lambda:append_content("2")), ("3", lambda:append_content("3")), ("", None),
("0", lambda:append_content("0")), (".", lambda:append_content(".")), ("=", calculate, 2) #代表“=”这个符号占两格，cospand=2)
]
    

row_idx=1
col_idx=0

for item in btn_list:
    text=item[0]
    cmd=item[1]
    colspan=item[2] if len(item)==3 else 1
    if text:
        btn=tk.Button(
            root,
            text=text,
            command=cmd,
            font=("Arial",16),
            width=5,
            height=2           
        )
        btn.grid(
            row=row_idx,
            column=col_idx,
            columnspan=colspan,
            padx=2,
            pady=2
        )
    col_idx+=colspan
    if col_idx>=4:
        col_idx=0
        row_idx+=1

root.mainloop()                
