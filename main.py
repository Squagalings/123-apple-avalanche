#   a123_apple_1.py
import turtle as trtl
import random


#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape


wn = trtl.Screen()
wn.setup(width=0.4, height=0.4)
wn.addshape(apple_image) # Make the screen aware of the new file


apple = trtl.Turtle()
letters = ["A","S","D","F","J","K","L"]
index=0
number_of_apples=7
apple_list={}


#-----functions-----
# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple):
  active_apple.shape(apple_image)
  draw_A(active_apple)
 
  wn.update()


def draw_A(active_apple):
  active_apple.color("black")


  curr_x=active_apple.xcor()
  curr_y=active_apple.ycor()


  active_apple.penup()
  active_apple.goto(curr_x-18,curr_y-40)
  active_apple.write("A",font=("Arial",55,"bold"))


  active_apple.goto(curr_x,curr_y)


def drop_apple():
  fall_apple(apple)


# causes apple to fall to ground
def fall_apple(active_apple):
  active_apple.clear()
  active_apple.setheading(270)
  active_apple.penup()
  active_apple.goto(active_apple.xcor(),-150)


  # x=active_apple.xcor()
  # y=active_apple.ycor()


#   a123_apple_letters.py
#TODO Create a function that takes a turtle as its parameter and gives that turtle (apple)
# a new location on the tree, only if the list of letters is not empty. Associate the
# turtle with a new letter selected at random from the list of letters
def label(active_apple):
  if len(letters)>0:
    index=random.randint(0,len(letters)-1)
    new_letter=letters.pop(index)
    new_x=random.randint(-150,150)
    new_y=random.randint(-150,150)
    
    active_apple.penup()
    active_apple.goto(new_x,new_y)
    turtle_update(active_apple,new_letter)
    apple_list[new_letter]=active_apple


#TODO Create a function that takes a turtle (apple) and its corresponding letter from the letter
# list and draws that letter on that turtle (apple)
def draw_apple_letter(active_apple,letter):
  active_apple.color("black")


  curr_x=active_apple.xcor()
  curr_y=active_apple.ycor()


  active_apple.penup()
  active_apple.goto(curr_x-18,curr_y-40)
  active_apple.write(letter,font=("Arial",55,"bold"))


  active_apple.goto(curr_x,curr_y)




#TODO Create a function that takes a turtle (apple) and its corresponding letter from the letter
# list and set that turtle to be shaped by the image file, call the letter drawing function,
# and update the Screen
def turtle_update(active_apple, letter):
  active_apple.shape(apple_image)
  draw_apple_letter(active_apple,letter)
  
  wn.update()

#TODO Iterate over the numbers from 0 to the number of apples, creating that many turtles
# calling your function that resets the apples by giving them a new random location
# add the new apples to a list of apples to be used in the rest of the program.
# The loop below executes the correct number of times by using the range() function
# to create a list of numbers to iterate over.
for i in range(0, number_of_apples):
  #Your code here
  new_apple=trtl.Turtle()
  label(new_apple)
  

#TODO Create a function that takes a letter as its parameter, uses that letter to retrieve the
# corresponding turtle (apple) and causes both to drop from the tree simultaneously. Once the
# apple and letter have dropped, call the apple reseting function.
def apple_drop(letter):
  if letter in apple_list:
    current_apple=apple_list[letter]
    apple_list.pop(letter)
    fall_apple(current_apple)
    label(current_apple)


#TODO define a function per letter that you will use in your program. Each function should check
# to see if the given letter is in the list of letters; if it is, it should drop the corresponding
# apple.


#TODO use the onkeypress method of wn to correlate the functions you defined above with each
# of the letters that the user might type.
# onkeypress requires that you name one function that must take
# no arguments to be called when the specified key is pressed.
def drop_a():
  apple_drop("A")
def drop_s():
  apple_drop("S")
def drop_d():
  apple_drop("D")
def drop_f():
  apple_drop("F")
def drop_j():
  apple_drop("J")
def drop_k():
  apple_drop("K")
def drop_l():
  apple_drop("L")


#-----function calls-----

# fall_apple(apple)
wn.onkeypress(drop_a,"a")
wn.onkeypress(drop_s,"s")
wn.onkeypress(drop_d,"d")
wn.onkeypress(drop_f,"f")
wn.onkeypress(drop_j,"j")
wn.onkeypress(drop_k,"k")
wn.onkeypress(drop_l,"l")
wn.listen()


wn.bgpic("background.gif")
wn.mainloop()

