from tkinter import *
from tkinter import colorchooser
line=False
rect=False
poly=False
polyg=[]
a=0
LINEWIDTH=0
LINEWIDTH1=0
mark=False
penil=False
mark1=False
mark2=False
recoler="White"
linoler="Black"
hexvalue=[]
def CLOSE():
    wk.destroy()
#FOR THE LINE
def STOP():
    global mark,penil,mark1,mark2
    mark=False
    penil=False
    mark1=False
    mark2=False
def MARKER():
    global mark,penil,mark1,mark2
    mark=True
    penil=False
    mark1=False
    mark2=False
def MARKER1():
    global mark,penil,mark1,mark2
    mark=False
    penil=True
    mark1=False
    mark2=False
def MARKER2():
    global mark,penil,mark1,mark2
    mark=False
    penil=False
    mark1=True
    mark2=False
def MARKER3():
    global mark,penil,mark1,mark2
    mark=False
    penil=False
    mark1=False
    mark2=True
def POLYGON():
    global rect,line,poly
    line=False
    rect=False
    poly=True
def RECTANGLE():
    global rect,line,poly
    line=False
    rect=True
    poly=False
def LINE():
    global line,rect,poly
    line=True
    poly=False
    rect=False
def SUBMIT():
    global LINEWIDTH
    LINEWIDTH=0
    LINEWIDTH=LINEWIDTH + scaler.get()
def SUBMIT1():
    global LINEWIDTH1
    LINEWIDTH1=0
    LINEWIDTH1=LINEWIDTH1 + scaler1.get()
def CLICK(event):
    global line,x_constant,y_constant
    x_constant=event.x
    y_constant=event.y
    if line==True:
        global e
        global r
        e=event.y
        r=event.x
    if rect==True:
        global e1
        global r1
        e1=event.y
        r1=event.x
    if poly==True:
        global e2
        global r2
        global polyg,a
        e2=event.y
        r2=event.x
        polyg.append(e2)
        polyg.append(r2)
        a+1
def HOLD(ef):
    global mark
    if mark==True:
        canvas.create_rectangle(ef.x,ef.y,ef.x+5,ef.y,width=5,fill=lioler)
    if penil==True:
        canvas.create_rectangle(ef.x,ef.y,ef.x+5,ef.y,width=1,fill=lioler)
    if mark1==True:
        canvas.create_rectangle(ef.x,y_constant,ef.x,y_constant,width=2,fill=lioler)
    if mark2==True:
        canvas.create_rectangle(x_constant,ef.y,x_constant,ef.y,width=2,fill=lioler)

def CLICK1(event):
    global rect,line,polyg,poly
    if line==True:
        canvas.create_line(r,e,event.x,event.y,width=LINEWIDTH,fill=linoler)
    if rect==True:
        canvas.create_rectangle(r1,e1,event.x,event.y,width=LINEWIDTH1,fill=recoler)
    if poly==True:
        canvas.create_polygon(polyg,width=LINEWIDTH)
        polyg=[]
def COLOR1():
    canvas.config(bg="Green")
def COLOR12():
    canvas.config(bg="Orange")
def COLOR13():
    canvas.config(bg="Yellow")
def COLOR14():
    canvas.config(bg="Light Blue")
def COLOR15():
    canvas.config(bg="White")
def COLOR16():
    canvas.config(bg="Pink")
def HEX():
    global recoler
    recoler=entry.get()
def HEX1():
    global lioler
    linoler=enry.get()
def COLORER():
    global de,Hex
    de=colorchooser.askcolor()
    Hex=de[1]
    hexvalue.append(Hex.upper())
def COLORER1():
    global hexvalue
    newtk=Toplevel()
    lab11=Label(newtk,text=hexvalue,font=("Comic Sans",30))
    lab11.pack()
    newtk.mainloop()
def CLEARALL():
    canvas.delete("all")
wk=Tk()
wk.geometry("960x650")
wk.resizable(False,False)
#IMAGES
BRUSH=PhotoImage(file="BRUSH.png")
REC=PhotoImage(file="REC.png")
POL=PhotoImage(file="POLY.png")
PEN=PhotoImage(file="PEN.png")
PENCIL=PhotoImage(file="PENCIL.png")
RULER=PhotoImage(file="RULER.png")
WEE=PhotoImage(file="WEESOFT.png")

wk.title("WEE SOFT PAINT.tool")
wk.iconphoto(False,WEE)
wk.bind("<Button-1>",CLICK)
wk.bind("<Button-3>",CLICK1)
wk.bind("<B1-Motion>",HOLD)
label=Label(wk,bg="#0080FF",width=30,height=43)
label.grid(row=1,column=0)
label8=Label(wk,bg="#0000FF",width=200,height=7)
label8.place(x=215,y=2)



canvas=Canvas(wk,width=700,height=600,bd=20,background="Light Blue")
canvas.place(x=215,y=50)

#BRUSHES
menubar=Menu(wk)               
wk.config(menu=menubar)
menu=Menu(menubar)
menu1=Menu(menubar)
menu2=Menu(menubar)

menubar.add_cascade(label="File",menu=menu)
menu.add_command(label="Exit",command=CLOSE)

menubar.add_cascade(label="Color Menu",menu=menu1)
menu1.add_command(label="COLOR TOOL",command=COLORER)
menu1.add_command(label="HEX DATA",command=COLORER1)

menubar.add_cascade(label="Help Menu",menu=menu2)
menu2.add_command(label="CLEAR CANVAS TOOL",command=CLEARALL)


brush=Label(text="BRUSHES",font=("Arial",20),bg="Light blue")
brush.place(x=40,y=10)
brush.lift()

frame=Frame(wk,width=180,height=400,background="White")
line=Button(frame,text="  LINE BRUSH  ",command=LINE,font=("Comic Sans",10),image=BRUSH,compound=LEFT,padx=12)
line.grid()
rectangle=Button(frame,text="RECTANGLE BRUSH",command=RECTANGLE,font=("Comic Sans",10),image=REC,compound=LEFT)
rectangle.grid()
poly=Button(frame,text="POLYGON BRUSH",font=("Comic Sans",10),command=POLYGON,padx=5,image=POL,compound=LEFT)
poly.grid()
frame.place(x=35,y=50)
frame.lift()

#COLOR AND WIDTH WIDGETS
scal=Label(text="TOOLS",font=("Arial",15),bg="Light blue")
scal.place(x=20,y=140)
scal.lift()
scale=Label(text="LINE/POLY WIDTH",font=("Arial",10),bg="Light blue")
scale.place(x=35,y=179)
scale.lift()
scaler=Scale(wk,from_=1,to=20,orient=HORIZONTAL)
scaler.place(x=35,y=205)
scaler.lift()
submit=Button(wk,text="GO",font=("Comic Sans",10),command=SUBMIT,pady=9,image=BRUSH,compound=LEFT)
submit.place(x=145,y=205)
submit.lift()

scale5=Label(text="RECTANGLE WIDTH",font=("Arial",10),bg="Light blue")
scale5.place(x=35,y=250)
scale5.lift()
scaler1=Scale(wk,from_=1,to=20,orient=HORIZONTAL)
scaler1.place(x=35,y=275)
scaler1.lift()
submit2=Button(wk,text="GO",font=("Comic Sans",10),command=SUBMIT1,pady=9,image=REC,compound=LEFT)
submit2.place(x=145,y=275)
submit2.lift()
label8.lift()


scale50=Label(text="PENS",font=("Arial",15),bg="Light blue")
scale50.place(x=70,y=350)
scale50.lift()
submit2=Button(wk,text="MARKER",font=("Comic Sans",10),pady=0,command=MARKER,image=PEN,compound=TOP)
submit2.place(x=30,y=390)
submit20=Button(wk,text="PENCIL",font=("Comic Sans",10),pady=0,command=MARKER1,image=PENCIL,compound=TOP)
submit20.place(x=110,y=390)
submit20=Button(wk,text="RULER TOOL-X",font=("Comic Sans",10),padx=10,command=MARKER2,image=RULER,compound=TOP)
submit20.place(x=40,y=480)
submit20=Button(wk,text="RULER TOOL-Y",font=("Comic Sans",10),padx=10,command=MARKER3)
submit20.place(x=40,y=560)
submit20=Button(wk,text="STOP USING PENS",font=("Comic Sans",10),padx=10,command=STOP)
submit20.place(x=30,y=600)


#COLOR TOP UI
scale50=Label(text="CANVAS COLOR",font=("Helvitica",15),bg="#00FF00")
scale50.place(x=250,y=40)
scale50.lift()
framey=Frame(wk)
framey.place(x=430,y=15)
framey.lift()
#BUTTONS OF FRAME
color1=Button(framey,bg="Green",width=5,height=2,relief=SUNKEN,command=COLOR1)
color1.grid(row=0,column=0)
color2=Button(framey,bg="Orange",width=5,height=2,relief=SUNKEN,command=COLOR12)
color2.grid(row=1,column=0)
color3=Button(framey,bg="Yellow",width=5,height=2,relief=SUNKEN,command=COLOR13)
color3.grid(row=0,column=1)
color4=Button(framey,bg="Light Blue",width=5,height=2,relief=SUNKEN,command=COLOR14)
color4.grid(row=1,column=1)
color5=Button(framey,bg="White",width=5,height=2,relief=SUNKEN,command=COLOR15)
color5.grid(row=0,column=2)
color6=Button(framey,bg="Pink",width=5,height=2,relief=SUNKEN,command=COLOR16)
color6.grid(row=1,column=2)

scale500=Label(text="RECTANGLE COLOR",font=("Helvitica",10),bg="#00FF00")
scale500.place(x=580,y=15)
scale500.lift()
entry=Entry(wk,font=("Helvitica",13))
entry.place(x=757,y=15)
framey.lift()
scal0=Button(text="HEX",font=("Helvitica",10),bg="#F0FF00",command=HEX)
scal0.place(x=718,y=15)
scal0.lift()

scae500=Label(text="LINE COLOR",font=("Helvitica",10),bg="#00FF00")
scae500.place(x=580,y=50)
scae500.lift()
enry=Entry(wk,font=("Helvitica",13))
enry.place(x=757,y=50)
framey.lift()
sca0=Button(text="HEX",font=("Helvitica",10),bg="#F0FF00",command=HEX1)
sca0.place(x=718,y=50)
sca0.lift()

wk.mainloop()