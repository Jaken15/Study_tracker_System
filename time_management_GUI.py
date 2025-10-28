from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import datetime
import sqlite3

conn = sqlite3.connect(r"C:\Users\pc\OneDrive\Desktop\data_base.db")
cursor = conn.cursor()

main_win = Tk()
main_win.geometry("960x420")
main_win.title("Main dash bord")

notebook = ttk.Notebook(main_win)

# gumawa ako ng tabs para ma view ang database 

dashbord1_frame = Frame(notebook,bg="lightblue",bd=3)
computer_programming = Frame(notebook,bg="lightblue",bd=3)
IntroductionToComputing = Frame(notebook,bg="lightblue",bd=3)
UnderStandingTheself = Frame(notebook,bg="lightblue",bd=3)
ContemporaryWorld = Frame(notebook,bg="lightblue",bd=3)
Mathematic_in_The_Modern = Frame(notebook,bg="lightblue",bd=3)

notebook.add(dashbord1_frame,text="Main dash bord")
notebook.add(computer_programming,text="Computer programming")
notebook.add(IntroductionToComputing,text="Introduction to Computing")
notebook.add(UnderStandingTheself,text="Understanding the self")
notebook.add(ContemporaryWorld,text="Contemporary world")
notebook.add(Mathematic_in_The_Modern,text="Mathematic in the modern world")
notebook.pack()

# Mag create ng treeview para sa computer programming
computer_programmingTree = ttk.Treeview(computer_programming)
computer_programmingTree["columns"] = ["topic","schedule","goal","notes","time_in","date"]

# tree view format

computer_programmingTree.column("topic",width=120,anchor="w")
computer_programmingTree.column("schedule",width=120,anchor="w")
computer_programmingTree.column("goal",width=160,anchor="w")
computer_programmingTree.column("notes",width=160,anchor="w")
computer_programmingTree.column("time_in",width=120,anchor="w")
computer_programmingTree.column("date",width=120,anchor="w")

# mag lalagay ng heading para sa mga columns ng computer programming 
computer_programmingTree.heading("topic",text="Topic",anchor="w")
computer_programmingTree.heading("schedule",text="Schedule",anchor="w")
computer_programmingTree.heading("notes",text="Goal",anchor="w")
computer_programmingTree.heading("goal",text="Notes",anchor="w")
computer_programmingTree.heading("time_in",text="Date",anchor="w")
computer_programmingTree.heading("date",text="Time in",anchor="w")

def computer_programmingfunc():
    cursor.execute("SELECT * FROM computer_programming")
    return cursor.fetchall()

for idx,data in enumerate(computer_programmingfunc(),start=1):
    computer_programmingTree.insert(parent="",text="",iid=idx,index="end",values=data)
computer_programmingTree.pack(pady=5,expand=True)

# tree viw para introduction to computing 

IntroductionToComputingTree = ttk.Treeview(IntroductionToComputing)
IntroductionToComputingTree["columns"] = ["topic","schedule","goal","notes","time_in","date"]

# gumawa ng format ng mga column 
IntroductionToComputingTree.column("topic",width=120,anchor="w")
IntroductionToComputingTree.column("schedule",width=120,anchor="w")
IntroductionToComputingTree.column("notes",width=160,anchor="w")
IntroductionToComputingTree.column("goal",width=160,anchor="w")
IntroductionToComputingTree.column("time_in",width=120,anchor="w")
IntroductionToComputingTree.column("date",width=120,anchor="w")

IntroductionToComputingTree.heading("topic",text="Topic",anchor="w")
IntroductionToComputingTree.heading("schedule",text="Schedule",anchor="w")
IntroductionToComputingTree.heading("notes",text="Notes",anchor="w")
IntroductionToComputingTree.heading("goal",text="Goal",anchor="w")
IntroductionToComputingTree.heading("time_in",text="Time in",anchor="w")
IntroductionToComputingTree.heading("date",text="Date",anchor="w")

UnderStandingTheselfTree = ttk.Treeview(UnderStandingTheself)

UnderStandingTheselfTree["columns"] = ["topic","schedule","notes","goal","time_in","date"]

UnderStandingTheselfTree.column("topic",width=120,anchor="w")
UnderStandingTheselfTree.column("schedule",width=120,anchor="w")
UnderStandingTheselfTree.column("notes",width=160,anchor="w")
UnderStandingTheselfTree.column("goal",width=160,anchor="w")
UnderStandingTheselfTree.column("time_in",width=120,anchor="w")
UnderStandingTheselfTree.column("date",width=120,anchor="w")

UnderStandingTheselfTree.heading("topic",text="Topic",anchor="w")
UnderStandingTheselfTree.heading("schedule",text="Schedule",anchor="w")
UnderStandingTheselfTree.heading("notes",text="Notes",anchor="w")
UnderStandingTheselfTree.heading("goal",text="Goal",anchor="w")
UnderStandingTheselfTree.heading("time_in",text="Time in",anchor="w")
UnderStandingTheselfTree.heading("date",text="Date",anchor="w")

ContemporaryWorldTree = ttk.Treeview(ContemporaryWorld)
ContemporaryWorldTree["columns"] = ["topic","schedule","notes","goal","time_in","date"]

ContemporaryWorldTree.column("topic",width=120,anchor="w")
ContemporaryWorldTree.column("schedule",width=120,anchor="w")
ContemporaryWorldTree.column("notes",width=120,anchor="w")
ContemporaryWorldTree.column("goal",width=120,anchor="w")
ContemporaryWorldTree.column("time_in",width=120,anchor="w")
ContemporaryWorldTree.column("date",width=120,anchor="w")

ContemporaryWorldTree.heading("topic",text="Topic",anchor="w")
ContemporaryWorldTree.heading("schedule",text="Schedule",anchor="w")
ContemporaryWorldTree.heading("notes",text="Notes",anchor="w")
ContemporaryWorldTree.heading("goal",text="Goal",anchor="w")
ContemporaryWorldTree.heading("time_in",text="Time in",anchor="w")
ContemporaryWorldTree.heading("date",text="date",anchor="w")

MathTree = ttk.Treeview(Mathematic_in_The_Modern)
MathTree["columns"] = ["topic","schedule","notes","goal","time_in","date"]

MathTree.column("topic",width=120,anchor="w")
MathTree.column("schedule",width=120,anchor="w")
MathTree.column("notes",width=120,anchor="w")
MathTree.column("goal",width=120,anchor="w")
MathTree.column("time_in",width=120,anchor="w")
MathTree.column("date",width=120,anchor="w")


MathTree.heading("topic",text="Topic",anchor="w")
MathTree.heading("schedule",text="Schedule",anchor="w")
MathTree.heading("notes",text="Notes",anchor="w")
MathTree.heading("goal",text="Goal",anchor="w")
MathTree.heading("time_in",text="Time in",anchor="w")
MathTree.heading("date",text="date",anchor="w")

def Mathdata():
    cursor.execute("SELECT * FROM Mathematic_In_The_Modern_World")
    return cursor.fetchall()

for idx,data in enumerate(Mathdata(),start=1):
    MathTree.insert(parent="",iid=idx,index="end",text="",values=data)
MathTree.pack(pady=5,expand=True)

def ContemporaryData():
    cursor.execute("SELECT * FROM Contermporary_World")
    return cursor.fetchall()

for idx,data in enumerate(ContemporaryData(),start=1):
    ContemporaryWorldTree.insert(parent="",iid=idx,index="end",text="",values=data)
ContemporaryWorldTree.pack(pady=5,expand=True)

def understandingSelftdata():
    cursor.execute("SELECT * FROM Understanding_The_Self")
    return cursor.fetchall()

for idx,data in enumerate(understandingSelftdata(),start=1):
    UnderStandingTheselfTree.insert(parent="",iid=idx,index="end",text="",values=data)
UnderStandingTheselfTree.pack(pady=5,expand=True)

def IntroductionToComputingFunc():
    cursor.execute("SELECT * FROM Introduction_To_Computing")
    return cursor.fetchall()

IntroductionToComputingTree.pack(pady=5,expand=True)

for idx,data in enumerate(IntroductionToComputingFunc(),start=1):
    IntroductionToComputingTree.insert(parent="",iid=idx,index="end",values=data)


class study_tracker:
    def __init__(self,subject,schedule,goal,notes):
        self.subject = subject
        self.schedule = schedule
        self.goal = goal
        self.notes = notes

    def submit(self,table_name):
        subject = self.subject
        schedule = self.schedule
        goal = self.goal
        notes = self.notes

        date_today = datetime.date.today()
        formatted_date = date_today.strftime("%B %d, %Y")
        now = datetime.datetime.now()
        formatted_time = now.strftime("%I:%M %p")

        entry_list = [
            (subject,schedule,goal,notes,formatted_date,formatted_time)
        ]

        for entry in entry_list:   
            placeholders = ",".join(["?"] * len(entry))
            query = f"INSERT INTO {table_name} VALUES ({placeholders})"
            cursor.execute(query,entry)
            conn.commit()

        
def exit(window):
    window.withdraw()

def checker(sub,topic,schedule,note,goal):
    topic_value = topic.get()
    schedule_value = schedule.get()
    note_value = note.get()
    goal_value = goal.get()

    if topic_value.strip() != "" and schedule_value.strip() != "" and note_value.strip() != "" and goal_value.strip() != "":
        user = study_tracker(topic_value,schedule_value,note_value,goal_value)
        user.submit(sub)
        topic.delete(0,END)
        schedule.delete(0,END)
        note.delete(0,END)
        goal.delete(0,END)
    else:
        messagebox.showwarning("Empty","Pls fill in the blank")


def Create_win(subject):

    create_win = Toplevel(main_win)
    create_frame = Frame(create_win,bg="lightblue")
    subject_entry = Entry(create_frame,width=30,font=("arial",12))
    schedule_entry = Entry(create_frame,width=30,font=("arial",12))
    notes_entry = Entry(create_frame,width=30,font=("arial",12))
    goal_entry = Entry(create_frame,width=30,font=("arial",12))

    inv_label = Label(create_frame,text="                                    ",bg="lightblue",font=("arial",20))
    subject_label = Label(create_frame,text="Topic",bg="lightblue")
    schedule_label = Label(create_frame,text="schedule",bg="lightblue")
    notes_label = Label(create_frame,text="Notes",bg="lightblue")
    goal_label = Label(create_frame,text="Goal",bg="lightblue")
    
    submit_button = Button(create_frame,text="Submit",width=15,font=("arial",12),command=lambda:checker(subject,subject_entry,schedule_entry,notes_entry,goal_entry))
    Exit_button = Button(create_frame,text="Exit",font=("arial",12),width=15,command=lambda:exit(create_win))

    inv_label.pack(pady=5)
    subject_label.pack(pady=5)
    subject_entry.pack(pady=5)
    schedule_label.pack(pady=5)
    schedule_entry.pack(pady=5)
    notes_label.pack(pady=5)
    notes_entry.pack(pady=5)
    goal_label.pack(pady=5)
    goal_entry.pack(pady=5)
    Exit_button.pack(pady=5)
    submit_button.pack(pady=5)
    create_frame.pack(pady=5,expand=True)
    create_win.geometry("420x420")

dashboard_label = Label(dashbord1_frame,text="Study Tracker System",font=("arial",12),bg="lightblue")
dashboard_label.pack(pady=5)

ComputerProgramming_button = Button(dashbord1_frame,text="Computer Programming",font=("arial",12),width=40,height=2,
                                    command=lambda:Create_win("Computer_Programming"))
ComputerProgramming_button.pack(pady=5)

IntroductionToComputing_button = Button(dashbord1_frame,text="Intorduction To Computing",font=("arial",12),width=40,height=2,
                                        command=lambda:Create_win("Introduction_To_Computing"))
IntroductionToComputing_button.pack(pady=5)

UnderStandingTheself_button = Button(dashbord1_frame,text="UnderStanding The Self",font=("arial",12),width=40,height=2,
                                     command=lambda:Create_win("Understanding_The_Self"))
UnderStandingTheself_button.pack(pady=5)

ContemporaryWorld_button = Button(dashbord1_frame,text="Contemporary World",font=("arial",12),width=40,height=2,
                                  command=lambda:Create_win("Contermporary_World"))
ContemporaryWorld_button.pack(pady=5)

Mathematic_in_The_Modern_World = Button(dashbord1_frame,text="Mathematic In The Modern World",font=("arial",12),width=40,height=2,
                                        command=lambda:Create_win("Mathematic_In_The_Modern_World"))
Mathematic_in_The_Modern_World.pack(pady=5)

main_win.mainloop()
conn.close()