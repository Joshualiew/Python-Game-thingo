import turtle
import random
import time
book_and_chapters = [
   "Genesis:50",
    "Exodus:40",
    "Leviticus:27",
    "Numbers:36",
    "Deuteronomy:34",
    "Joshua:24",
    "Judges:21",
    "Ruth:4",
    "1 Samuel:31",
    "2 Samuel:24",
    "1 Kings:22",
    "2 Kings:25",
    "1 Chronicles:29",
    "2 Chronicles:36",
    "Ezra:10",
    "Nehemiah:13",
    "Esther:10",
    "Job:42",
    "Psalms:150",
    "Provebs:31",
    "Ecclesiastes:12",
    "Song of Solomon:8",
    "Isaiah:66",
    "Jeremiah:52",
    "Lamentations:5",
    "Ezekiel:48",
    "Daniel:12",
    "Hosea:14",
    "Joel:3",
    "Amos:9",
    "Obadiah:1",
    "Jonah:4",
    "Micah:7",
    "Nahum:3",
    "Habakkuk:3",
    "Zepaniah:3",
    "Haggai:2",
    "Zechariah:14",
    "Malachi:4",
    "Matthew:28",
    "Mark:16",
    "Luke:24",
    "John:21",
    "Act:28",
    "Romans:16",
    "1 Corinthians:16",
    "2 Corinthians:13",
    "Galatians:6",
    "Epesians:6",
    "Pilippians:4",
    "Colossians:4",
    "1 Thessalonians:5",
    "2 Thessalonians:3",
    "1 Timothy:",
    "2 Timothy:4",
    "Titus:3",
    "Philemon:1",
    "Hebrews:13",
    "James:5",
    "1 Peter:5",
    "2 Peter:3",
    "1 John:5",
    "2 John:1",
    "3 John:1",
    "Jude:1",
    "Revelation:22"
]
#Setting up varibles"
lives = 3
scored = 0
user_input = []
running = True
wordy = ""
name = ""
q = ["First.txt", "Second.txt", "Third.txt", "Fourth.txt"]
b = 100
h = 1
#Definitions"
   
def wrote(words,turtle): #Making it easier to write#
       turtle.write(words ,font=("Times New Roman",60, "normal"),align = 'center')
def setup_turtle(x,y,turtled):#Making it easier to create a turtle#
    turtled = turtle.Turtle()
    turtled.penup()
    turtled.hideturtle()
    turtled.speed(0)
    
    turtled.goto(x,y)
    return turtled
screen = turtle.Screen()
screen.bgcolor("orange")
screen.setup(989,700)
question = setup_turtle(0,0,"question")
book = setup_turtle(21,-100,"book")
score = setup_turtle(455,222,"score")
l = setup_turtle(-470,222,"l")
answer = setup_turtle(0,-20,"answer")
t = setup_turtle(15,-209,"t")
line = setup_turtle(-273,-217,"line")
playagain = setup_turtle(42,-330,"playagain")
opening = setup_turtle(0,0,'opening')
opening2 = setup_turtle(0,-100,'opening2')
rectturt = setup_turtle(0,0,'rectturt')
emma = setup_turtle(0,0,"emma")



def rectangle(x_1,y_1,x_2,y_2,colour):
   global screen
   screen.tracer(0)
   rectturt.color(colour)
   rectturt.penup()
   rectturt.goto(x_1,y_1)
   rectturt.pendown()
   rectturt.begin_fill()
   for i in range(2):
      rectturt.forward(x_2-x_1)
      rectturt.left(90)
      rectturt.forward(y_2-y_1)
      rectturt.left(90)
   rectturt.end_fill()
   screen.update()
   screen.tracer(1,10)
   return rectturt

def first_screen():
   rectangle(320,225,650,300,"gold")#score
   rectangle(-609,225,-329,300,"gold")#Lives
   rectangle(-443,-103,455,81,"gold")
   line.penup()
   line.goto(-273,-217)
   line.pendown()
   line.pendown()
   line.forward(551)


first_screen()

def enter():
    global running
    running = False
    t.clear()
    main_program()


def add(x):# for onkey numbers
  if running == True:
    global tree
    global wordy
    user_input.append(x)
    wordy = ""
    for i in user_input:
      wordy = wordy + i
    t.clear()
    wrote(wordy,t)

def backspace():#For onkey backspace
  if running == True:
    global tree
    global wordy
    wordy = ""
    user_input.pop()
    for i in user_input:
      wordy = wordy + i
    t.clear()
    wrote(wordy,t)
def o(x,y): #To find coordinates on turtle screem
  print(x)
  print(y)


def checking_answer():
    global wordy
    global random_book_split
    global lives
    global scored
    global user_input
    global solution
    global running
    
    wordy = ""
    print(name)
    for i in user_input:
       wordy = wordy + i
    print(wordy)
    print(solution)
    if int(wordy) == int(solution):
       scored +=1
       book.clear()
       question.clear()
       wrote("Correct", answer)
       score.clear()
       wrote("Score: " + str(scored), score)
       time.sleep(0.5)
    else:
        lives -= 1
        book.clear()
        question.clear()
        wrote("Incorrect", answer)
        time.sleep(0.5)
        answer.clear()
        wrote("The Answer was " + solution, answer )
        l.clear()
        wrote("Lives: "+str(lives) , l)
        time.sleep(0.5)    
        if lives <1:
           running = False
           end_screen()
    answer.clear()
    user_input = []

   
def main_program():
   global running
   global solution
   wordy = ""
   print(name)
   checking_answer()
   wrote("Lives: "+str(lives) , l)
   wrote("Score: " + str(scored), score)
######
   if lives>0:
    random_number = random.randint(0,65)
    random_book = book_and_chapters[random_number]
    random_book_split= random_book.split(":")
    thing = random_book_split[0]
    solution = random_book_split[1]
    wrote("How many chapters are in?",question)
    wrote(thing,book)
    
    print(thing)

    running = True
def final_screen():
   rectturt.clear()
   question.clear()
   line.clear()
   l.clear()
   score.clear()
   answer.clear()
   rectangle(-327,-248,307,276,"gold")
def end_screen():
   global h
   global b
   global q
   global name
   global scored
      
   final_screen()
   question.goto(0,200)
   wrote("SCOREBOARD",question)
   question.goto(0,140)
   wrote("NAME      SCORE",question)
   b = 1
   h=1
      

   for i in q:

      print(i)
      with open(i,"r") as f:
         z = f.read()
         if " " in z:
            z = z.split()
            if scored >= int(z[1]):
               for l in range(len(q)-b):
                  print(l)
                  with open(q[2-l],"r") as f:
                     filing = f.read()
                     with open(q[3-l],"w") as p:
                        
                        p.write(filing)
               with open(i, "w") as y:
                  y.write(name +" "+ str(scored))
               break
            b += 1
         else:
            
            with open(i,"w") as y:
               y.write(name +" "+ str(scored))
            break


         print(z[1])
         
               
   for i in q:
      emma.goto(-294,b)
      with open(i, "r") as f:
         z = f.read()
         print(z)
         if " " in z:
            z = z.split()
            print(z)
            print("hi")
         else:
            z = ["",""]
         emma.write(str(h)+"."+z[0] ,font=("Times New Roman",40, "normal"),align = 'left')
         emma.goto(53,b)
         emma.write(z[1] ,font=("Times New Roman",40, "normal"),align = 'left')
         b -= 50
         h += 1

   question.goto(0,270)
   wrote("Game Over", question)
   wrote("Press enter to play again",playagain)
   screen.onkey(lambda: entering(), "Return")
name = "green"
scored = 3
end_screen()
def switching_place():
   return
   

def entering():
   global scored
   global lives
   playagain.clear()
   scored = 0
   lives = 3
   l.clear()
   score.clear()
   rectturt.clear()
   emma.clear()
   question.goto(0,0)
   first_screen()
   wrote("Lives: "+str(lives) , l)
   wrote("Score: " + str(scored), score)
   in_the_begining()
   entered()
   

########################333

def entered():
   global solution
   global wordy
   global user_input
   global running
   global name
   running = False
   if name == "":
      name= wordy
   print(name)
   question.clear()
   user_input = []
   
   wrote("Hello "+name, opening)
   time.sleep(1)
   opening.clear()
   wrote("A book of the bible",opening) 
   wrote(" will appear on the screen",opening2)
   time.sleep(1)
   opening.clear()
   opening2.clear()
   wrote("And you just type",opening)
   wrote("in your guess.",opening2)
   time.sleep(1)
   opening.clear()
   opening2.clear()
   wrote("However",opening)
   time.sleep(1)
   opening.clear()
   opening2.clear()
   wrote("You can only can only",opening)
   wrote("make three mistakes.",opening2)
   time.sleep(1)
   opening.clear()
   opening2.clear()
   wrote(" Good luck!", opening)
   time.sleep(2)
   t.clear()
   opening.clear()
   opening2.clear()
   running = True
   wrote("How many chapters are in?",question)
######
   random_number = random.randint(0,65)
   random_book = book_and_chapters[random_number]
   random_book_split= random_book.split(":")
   thing = random_book_split[0]
   solution = random_book_split[1]
   print(thing)
   wrote(thing,book)
   #####
   wrote("Lives: "+str(lives) , l)
   wrote("Score: " + str(scored), score)


   screen.onkey(lambda: enter(), "Return")
   for i in "QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm_":
      screen.onkey(lambda x = i: None,i)


#####start   
def in_the_begining():
   wrote("What is your name?", question)
   for i in "0123456789qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM_":
      screen.onkey(lambda x = i: add(x), i)
   screen.onkey(lambda: entered(), "Return")
   screen.onkey(lambda: backspace(), "BackSpace")
#in_the_begining()

screen.onscreenclick(o)
screen.listen()


screen.mainloop()
