from tkinter import *
import openpyxl
import random
from PIL import Image, ImageTk

#Class that represents a player or staff
class OC:
    def __init__(self, name, team, image):
        self.name = name    #The player's name
        self.team = team    #The player's team
        if(image not in ['N/A', '#VALUE!']):
            self.image = Image.open(f'Images\\{image}.webp').resize([50,50])  #The player's image
            self.image = ImageTk.PhotoImage(self.image.resize([int(60*(self.image.width)/(self.image.height)),60]))
        else:
            self.image = image  #No image
        pass

excel_file = None   #where the excel file is stored

playerList = [] #List of players extracted
staffList = []  #List of coach and manager extracted
rand_staff = None  #Tells whether to randomize the staff

#Check whether the player is already in the team
def CheckDuplicate(player):
    alreadyIn = []
    for p in playerList:
        alreadyIn.append(p.name)
    return (player.name in alreadyIn)

#Add a random player to the team
def GetRandomPlayer(sheet):
    index = random.randrange(1, sheet.max_row)
    p = OC(sheet[f"D{index}"].value, sheet[f"C{index}"].value, sheet[f"E{index}"].value)
    while CheckDuplicate(p):
        index = random.randrange(1, sheet.max_row)
        p = OC(sheet[f"D{index}"].value, sheet[f"C{index}"].value, sheet[f"E{index}"].value)
    playerList.append(p)

#Add a random staff member
def GetRandomStaff(sheet):
    index = random.randrange(1,sheet.max_row)
    s = OC(sheet[f"D{index}"].value, sheet[f"C{index}"].value, sheet[f"E{index}"].value)
    staffList.append(s)

#Randomize the team
def Randomize(GKn, DFn, MFn, FWn):
    excel_file = openpyxl.load_workbook("IESL.xlsx")
    for i in range(GKn):
        GetRandomPlayer(excel_file['GKs'])
    for i in range(DFn):
        GetRandomPlayer(excel_file['DFs'])
    for i in range(MFn):
        GetRandomPlayer(excel_file['MFs'])
    for i in range(FWn):
        GetRandomPlayer(excel_file['FWs'])
    if rand_staff:
        GetRandomStaff(excel_file['COs'])
        GetRandomStaff(excel_file['MGs'])
    excel_file.close()

#Create a window to copy-paste the teamlist
def CopyPasteTeam(team):
    copyPage = Toplevel(team)
    copyPage.title('Copy')
    teamText = f'Players:\n'
    for p in playerList:
        teamText+= f'{p.name} ({p.team})\n'
    if rand_staff:
        teamText+= f'Staff:\n'
        for s in staffList:
                teamText+= f'{s.name} ({s.team})\n'
    T = Text(copyPage)
    T.pack()
    T.insert(END, teamText)
    Button(copyPage, text='Close', command=copyPage.destroy).pack()
    copyPage.mainloop()

#Show the randomized team in a new window
def PrintTeam():
    teamPage = Toplevel(root)
    teamPage.title("Your team")
    Label(teamPage, text="Players:").grid(row=0, column=0)
    i = 1
    offset = 0
    for player in playerList:
        Label(teamPage, text=player.name).grid(row=i,column=0+offset*3)
        Label(teamPage, text=f'({player.team})').grid(row=i,column=1+offset*3)
        if(player.image not in ['N/A', '#VALUE!']):
            Label(teamPage, image=player.image).grid(row=i,column=2+offset*3)
        if i==11:
            i=1
            offset=offset+1
        else:
            i=i+1
    if offset>0:
        Button(teamPage, text='Copy', command=lambda: CopyPasteTeam(teamPage)).grid(row=12, column=0)
    else:
        Button(teamPage, text='Copy', command=lambda: CopyPasteTeam(teamPage)).grid(row=i, column=0)
    if(rand_staff):
        Label(teamPage, text="Staff:").grid(row=0, column=3+offset*3)
        i=1
        for staff in staffList:
            Label(teamPage, text=staff.name).grid(row=i,column=3+offset*3)
            Label(teamPage, text=f'({staff.team})').grid(row=i,column=4+offset*3)
            if(staff.image not in ['N/A', '#VALUE!']):
                Label(teamPage, image=staff.image).grid(row=i,column=5+offset*3)
            i=i+1
    
    teamPage.mainloop()

#Design window
root = Tk()
root.title("IESL Randomizer")
root.geometry("600x400")
root.iconphoto(True, PhotoImage("Logo", file="logo.png"))

titleLabel = Label(root, text="IESL Randomizer (made by Iper)", height=2).pack()
introLabel = Label(root, text="Welcome to the IESL Randomizer!").pack(anchor='w')
instructionLabel = Label(root, text="Input the formation").pack(anchor='w')

inputFrame = Frame(root)
Label(inputFrame, text="Goalkeepers:").grid(row=0,column=0)
Label(inputFrame, text="Defenders:").grid(row=1,column=0)
Label(inputFrame, text="Midfielders:").grid(row=2,column=0)
Label(inputFrame, text="Forwards:").grid(row=3,column=0)
Label(inputFrame, text="Randomize staff").grid(row=4,column=0)
GKnumb_var = IntVar(inputFrame)
DFnumb_var = IntVar(inputFrame)
MFnumb_var = IntVar(inputFrame)
FWnumb_var = IntVar(inputFrame)
staff_var = BooleanVar(inputFrame)
Entry(inputFrame, textvariable=GKnumb_var).grid(row=0, column=1)
Entry(inputFrame, textvariable=DFnumb_var).grid(row=1, column=1)
Entry(inputFrame, textvariable=MFnumb_var).grid(row=2, column=1)
Entry(inputFrame, textvariable=FWnumb_var).grid(row=3, column=1)
Checkbutton(inputFrame, variable=staff_var).grid(row=4, column=1)
inputFrame.pack(anchor='w')

#Start the randomization
def StartRandomize():
    playerList.clear()
    staffList.clear()
    global rand_staff
    rand_staff = staff_var.get()
    Randomize(GKnumb_var.get(), DFnumb_var.get(), MFnumb_var.get(), FWnumb_var.get())
    PrintTeam()
    
Button(root, text="Randomize!", background="Orange", command=StartRandomize).pack(anchor="w")
root.mainloop()
