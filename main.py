#################################################################
# Pacman Ghost Surge in Python with PyGame
# Survival Mode Starter File
#
# BASED ON:
#   Pacman in Python with PyGame
#   https://github.com/hbokmann/Pacman
#
# PROJECT GOAL:
#   Turn Pacman into a survival-mode game where ghosts multiply
#   over time.
#
# FEATURES TO BUILD:
#   1. Every 30 seconds, the number of EACH ghost type doubles.
#      1 Blinky becomes 2, then 4, then 8, then 16, then 32.
#   2. Each ghost type stops at 32 ghosts.
#      Blinky = 32 max, Pinky = 32 max, Inky = 32 max, Clyde = 32 max
#      Total max ghost count = 128 ghosts
#   3. Display the current ghost count on screen.
#   4. When Pacman touches a ghost, that ghost is removed
#      instead of causing immediate Game Over.
#   5. Game Over only happens when there are 128 or more ghosts
#      on screen at the same time.
#
# HOW TO RUN:
#   python main.py
#
# Every place to add code is marked with "TODO".
# Use Ctrl+F and search "TODO" to find them all.
#################################################################

import pygame

black = (0,0,0)
white = (255,255,255)
blue = (0,0,255)
green = (0,255,0)
red = (255,0,0)
purple = (255,0,255)
yellow = ( 255, 255, 0)

Trollicon=pygame.image.load('images/Trollman.png')
pygame.display.set_icon(Trollicon)

#Add music
pygame.mixer.init()
pygame.mixer.music.load('pacman.mp3')
pygame.mixer.music.play(-1, 0.0)

# This class represents the bar at the bottom that the player controls
class Wall(pygame.sprite.Sprite):
    # Constructor function
    def __init__(self,x,y,width,height, color):
        # Call the parent's constructor
        pygame.sprite.Sprite.__init__(self)

        # Make a blue wall, of the size specified in the parameters
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        # Make our top-left corner the passed-in location.
        self.rect = self.image.get_rect()
        self.rect.top = y
        self.rect.left = x

# This creates all the walls in room 1
def setupRoomOne(all_sprites_list):
    # Make the walls. (x_pos, y_pos, width, height)
    wall_list=pygame.sprite.RenderPlain()

    # This is a list of walls. Each is in the form [x, y, width, height]
    walls = [ [0,0,6,600],
              [0,0,600,6],
              [0,600,606,6],
              [600,0,6,606],
              [300,0,6,66],
              [60,60,186,6],
              [360,60,186,6],
              [60,120,66,6],
              [60,120,6,126],
              [180,120,246,6],
              [300,120,6,66],
              [480,120,66,6],
              [540,120,6,126],
              [120,180,126,6],
              [120,180,6,126],
              [360,180,126,6],
              [480,180,6,126],
              [180,240,6,126],
              [180,360,246,6],
              [420,240,6,126],
              [240,240,42,6],
              [324,240,42,6],
              [240,240,6,66],
              [240,300,126,6],
              [360,240,6,66],
              [0,300,66,6],
              [540,300,66,6],
              [60,360,66,6],
              [60,360,6,186],
              [480,360,66,6],
              [540,360,6,186],
              [120,420,366,6],
              [120,420,6,66],
              [480,420,6,66],
              [180,480,246,6],
              [300,480,6,66],
              [120,540,126,6],
              [360,540,126,6]
            ]

    # Loop through the list. Create the wall, add it to the list
    for item in walls:
        wall=Wall(item[0],item[1],item[2],item[3],blue)
        wall_list.add(wall)
        all_sprites_list.add(wall)

    # return our new list
    return wall_list

def setupGate(all_sprites_list):
    gate = pygame.sprite.RenderPlain()
    gate.add(Wall(282,242,42,2,white))
    all_sprites_list.add(gate)
    return gate

# This class represents the ball
# It derives from the "Sprite" class in Pygame
class Block(pygame.sprite.Sprite):

    # Constructor. Pass in the color of the block,
    # and its x and y position
    def __init__(self, color, width, height):
        # Call the parent class (Sprite) constructor
        pygame.sprite.Sprite.__init__(self)

        # Create an image of the block, and fill it with a color.
        # This could also be an image loaded from the disk.
        self.image = pygame.Surface([width, height])
        self.image.fill(white)
        self.image.set_colorkey(white)
        pygame.draw.ellipse(self.image,color,[0,0,width,height])

        # Fetch the rectangle object that has the dimensions of the image
        # image.
        # Update the position of this object by setting the values
        # of rect.x and rect.y
        self.rect = self.image.get_rect()

# This class represents the bar at the bottom that the player controls
class Player(pygame.sprite.Sprite):

    # Set speed vector
    change_x=0
    change_y=0

    # Constructor function
    def __init__(self,x,y, filename):
        # Call the parent's constructor
        pygame.sprite.Sprite.__init__(self)

        # Set height, width
        self.image = pygame.image.load(filename).convert()

        # Make our top-left corner the passed-in location.
        self.rect = self.image.get_rect()
        self.rect.top = y
        self.rect.left = x
        self.prev_x = x
        self.prev_y = y
        self.turn = 0
        self.steps = 0

    # Clear the speed of the player
    def prevdirection(self):
        self.prev_x = self.change_x
        self.prev_y = self.change_y

    # Change the speed of the player
    def changespeed(self,x,y):
        self.change_x+=x
        self.change_y+=y

    # Find a new position for the player
    def update(self,walls,gate):
        # Get the old position, in case we need to go back to it

        old_x=self.rect.left
        new_x=old_x+self.change_x
        prev_x=old_x+self.prev_x
        self.rect.left = new_x

        old_y=self.rect.top
        new_y=old_y+self.change_y
        prev_y=old_y+self.prev_y

        # Did this update cause us to hit a wall?
        x_collide = pygame.sprite.spritecollide(self, walls, False)
        if x_collide:
            # Whoops, hit a wall. Go back to the old position
            self.rect.left=old_x
        else:
            self.rect.top = new_y

            # Did this update cause us to hit a wall?
            y_collide = pygame.sprite.spritecollide(self, walls, False)
            if y_collide:
                # Whoops, hit a wall. Go back to the old position
                self.rect.top=old_y

        if gate != False:
            gate_hit = pygame.sprite.spritecollide(self, gate, False)
            if gate_hit:
                self.rect.left=old_x
                self.rect.top=old_y

#Inheritime Player klassist
class Ghost(Player):
    # Change the speed of the ghost
    def changespeed(self,list,ghost,turn,steps,l):
        try:
            z=list[turn][2]
            if steps < z:
                self.change_x=list[turn][0]
                self.change_y=list[turn][1]
                steps+=1
            else:
                if turn < l:
                    turn+=1
                elif ghost == "clyde":
                    turn = 2
                else:
                    turn = 0
                self.change_x=list[turn][0]
                self.change_y=list[turn][1]
                steps = 0
            return [turn,steps]
        except IndexError:
            return [0,0]

Pinky_directions = [
[0,-30,4],
[15,0,9],
[0,15,11],
[-15,0,23],
[0,15,7],
[15,0,3],
[0,-15,3],
[15,0,19],
[0,15,3],
[15,0,3],
[0,15,3],
[15,0,3],
[0,-15,15],
[-15,0,7],
[0,15,3],
[-15,0,19],
[0,-15,11],
[15,0,9]
]

Blinky_directions = [
[0,-15,4],
[15,0,9],
[0,15,11],
[15,0,3],
[0,15,7],
[-15,0,11],
[0,15,3],
[15,0,15],
[0,-15,15],
[15,0,3],
[0,-15,11],
[-15,0,3],
[0,-15,11],
[-15,0,3],
[0,-15,3],
[-15,0,7],
[0,-15,3],
[15,0,15],
[0,15,15],
[-15,0,3],
[0,15,3],
[-15,0,3],
[0,-15,7],
[-15,0,3],
[0,15,7],
[-15,0,11],
[0,-15,7],
[15,0,5]
]

Inky_directions = [
[30,0,2],
[0,-15,4],
[15,0,10],
[0,15,7],
[15,0,3],
[0,-15,3],
[15,0,3],
[0,-15,15],
[-15,0,15],
[0,15,3],
[15,0,15],
[0,15,11],
[-15,0,3],
[0,-15,7],
[-15,0,11],
[0,15,3],
[-15,0,11],
[0,15,7],
[-15,0,3],
[0,-15,3],
[-15,0,3],
[0,-15,15],
[15,0,15],
[0,15,3],
[-15,0,15],
[0,15,11],
[15,0,3],
[0,-15,11],
[15,0,11],
[0,15,3],
[15,0,1],
]

Clyde_directions = [
[-30,0,2],
[0,-15,4],
[15,0,5],
[0,15,7],
[-15,0,11],
[0,-15,7],
[-15,0,3],
[0,15,7],
[-15,0,7],
[0,15,15],
[15,0,15],
[0,-15,3],
[-15,0,11],
[0,-15,7],
[15,0,3],
[0,-15,11],
[15,0,9],
]

pl = len(Pinky_directions)-1
bl = len(Blinky_directions)-1
il = len(Inky_directions)-1
cl = len(Clyde_directions)-1

# Call this function so the Pygame library can initialize itself
pygame.init()

# Create an 606x606 sized screen
screen = pygame.display.set_mode([606, 606])

# Set the title of the window
pygame.display.set_caption('Pacman Ghost Surge')

# Create a surface we can draw on
background = pygame.Surface(screen.get_size())

# Used for converting color maps and such
background = background.convert()

# Fill the screen with a black background
background.fill(black)

clock = pygame.time.Clock()

pygame.font.init()
font = pygame.font.Font("freesansbold.ttf", 24)

#default locations for Pacman and monstas
w = 303-16 #Width
p_h = (7*60)+19 #Pacman height
m_h = (4*60)+19 #Monster height
b_h = (3*60)+19 #Binky height
i_w = 303-16-32 #Inky width
c_w = 303+(32-16) #Clyde width


#################################################################
# TODO 7 (Task 3, Part D): define duplicate_ghost(gi, monsta_list, asl) here.
# It must sit ABOVE the startGame() call at the bottom of the file.
# Write your pseudocode as comments first.
#################################################################

# Loop through each ghost type list in gi.
# Save the surrent number of ghosts before adding any new ghosts.
# Work out how many new ghosts are needed to double the current count.
# Make sure the ghost type never goes above 32 ghosts.
# Create the new ghosts.
# Add each new ghost to its correct ghost type list.
# Add each new ghost to monsta_list for collision detection.
# Add each new ghost to asl so it can be drawn on the screen.

def duplicate_ghost(gi, monsta_list, asl):
    ghost_data = [(w,b_h, "images/Blinky.png"), (w,m_h, "images/Pinky.png"), (i_w,m_h, "images/Inky.png"), (c_w,m_h, "images/Clyde.png")]
    for t in range(4):
        current = len(gi[t])
        if current == 0:
            to_add = 1
        else:
            to_add = min(current, 32 - current)
        for n in range(to_add):
                x,y,image = ghost_data[t]
                new_ghost = Ghost(x,y,image)
                gi[t].append(new_ghost)
                monsta_list.add(new_ghost)
                asl.add(new_ghost)
        print(len(gi[t]))

def startGame():

    all_sprites_list = pygame.sprite.RenderPlain()

    block_list = pygame.sprite.RenderPlain()

    monsta_list = pygame.sprite.RenderPlain()

    pacman_collide = pygame.sprite.RenderPlain()

    wall_list = setupRoomOne(all_sprites_list)

    gate = setupGate(all_sprites_list)

    p_turn = 0
    p_steps = 0

    b_turn = 0
    b_steps = 0

    i_turn = 0
    i_steps = 0

    c_turn = 0
    c_steps = 0

    # Create the player paddle object
    Pacman = Player( w, p_h, "images/Trollman.png" )
    all_sprites_list.add(Pacman)
    pacman_collide.add(Pacman)

    Blinky=Ghost( w, b_h, "images/Blinky.png" )
    monsta_list.add(Blinky)
    all_sprites_list.add(Blinky)

    Pinky=Ghost( w, m_h, "images/Pinky.png" )
    monsta_list.add(Pinky)
    all_sprites_list.add(Pinky)

    Inky=Ghost( i_w, m_h, "images/Inky.png" )
    monsta_list.add(Inky)
    all_sprites_list.add(Inky)

    Clyde=Ghost( c_w, m_h, "images/Clyde.png" )
    monsta_list.add(Clyde)
    all_sprites_list.add(Clyde)

    # TODO 1 (Task 3, Part A): create the four ghost tracking lists
    # and the ghost_instances master list here.

    blinky_instances = [Blinky]
    pinky_instances = [Pinky] 
    inky_instances = [Inky]
    clyde_instances = [Clyde]

    ghost_instances = [blinky_instances, pinky_instances, inky_instances, clyde_instances]

    # TODO 2 (Task 3, Part B): start the 30-second repeating timer here.

    pygame.time.set_timer(pygame.USEREVENT + 1, 30000)

    # TODO 8 (Task 5): record the game start time and create a
    # ghosts-removed counter here.

    start_time = pygame.time.get_ticks()
    ghosts_removed = 0

    # Draw the grid
    for row in range(19):
        for column in range(19):
            if (row == 7 or row == 8) and (column == 8 or column == 9 or column == 10):
                continue
            else:
                block = Block(yellow, 4, 4)

                # Set a random location for the block
                block.rect.x = (30*column+6)+26
                block.rect.y = (30*row+6)+26

                b_collide = pygame.sprite.spritecollide(block, wall_list, False)
                p_collide = pygame.sprite.spritecollide(block, pacman_collide, False)
                if b_collide:
                    continue
                elif p_collide:
                    continue
                else:
                    # Add the block to the list of objects
                    block_list.add(block)
                    all_sprites_list.add(block)

    bll = len(block_list)

    score = 0

    done = False

    i = 0

    while done == False:
        # ALL EVENT PROCESSING SHOULD GO BELOW THIS COMMENT
        for event in pygame.event.get():

            # TODO 3 (Task 3, Part C): check for the timer event and
            # call duplicate_ghost here.

            if event. type == pygame.USEREVENT + 1: duplicate_ghost(ghost_instances, monsta_list, all_sprites_list)

            if event.type == pygame.QUIT:
                done=True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    Pacman.changespeed(-30,0)
                if event.key == pygame.K_RIGHT:
                    Pacman.changespeed(30,0)
                if event.key == pygame.K_UP:
                    Pacman.changespeed(0,-30)
                if event.key == pygame.K_DOWN:
                    Pacman.changespeed(0,30)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    Pacman.changespeed(30,0)
                if event.key == pygame.K_RIGHT:
                    Pacman.changespeed(-30,0)
                if event.key == pygame.K_UP:
                    Pacman.changespeed(0,30)
                if event.key == pygame.K_DOWN:
                    Pacman.changespeed(0,-30)

        # ALL EVENT PROCESSING SHOULD GO ABOVE THIS COMMENT

        # ALL GAME LOGIC SHOULD GO BELOW THIS COMMENT
        Pacman.update(wall_list,gate)

        # TODO 4 (Task 4, Part A): each block below moves ONE ghost.
        # Change each block into a for loop over that ghost type's list
        # so every duplicated ghost moves too.

        for pinky in pinky_instances:
            returned = pinky.changespeed(Pinky_directions,False,pinky.turn,pinky.steps,pl)
            pinky.turn = returned[0]
            pinky.steps = returned[1]
            pinky.changespeed(Pinky_directions,False,pinky.turn,pinky.steps,pl)
            pinky.update(wall_list,False)

        for blinky in blinky_instances:
            returned = blinky.changespeed(Blinky_directions,False,blinky.turn,blinky.steps,bl)
            blinky.turn = returned[0]
            blinky.steps = returned[1]
            blinky.changespeed(Blinky_directions,False,blinky.turn,blinky.steps,bl)
            blinky.update(wall_list,False)

        for inky in inky_instances:
            returned = inky.changespeed(Inky_directions,False,inky.turn,inky.steps,il)
            inky.turn = returned[0]
            inky.steps = returned[1]
            inky.changespeed(Inky_directions,False,inky.turn,inky.steps,il)
            inky.update(wall_list,False)

        for clyde in clyde_instances:   
            returned = clyde.changespeed(Clyde_directions,"clyde",clyde.turn,clyde.steps,cl)
            clyde.turn = returned[0]
            clyde.steps = returned[1]
            clyde.changespeed(Clyde_directions,"clyde",clyde.turn,clyde.steps,cl)
            clyde.update(wall_list,False)

        # See if the Pacman block has collided with anything.
        blocks_hit_list = pygame.sprite.spritecollide(Pacman, block_list, True)

        # Check the list of collisions.
        if len(blocks_hit_list) > 0:
            score +=len(blocks_hit_list)

        # ALL GAME LOGIC SHOULD GO ABOVE THIS COMMENT

        # ALL CODE TO DRAW SHOULD GO BELOW THIS COMMENT
        screen.fill(black)

        wall_list.draw(screen)
        gate.draw(screen)
        all_sprites_list.draw(screen)
        monsta_list.draw(screen)

        text=font.render("Score: "+str(score)+"/"+str(bll), True, red)
        screen.blit(text, [10, 10])

        # TODO 5 (Task 4, Part B): draw "Ghosts: N" on screen here.
        ghost_count = len(monsta_list)
        ghost_text = font.render("Ghosts: " + str(ghost_count), True, white)
        screen.blit(ghost_text, [10,40])

        # TODO 8 (Task 5): draw survival time and ghosts removed here.

        survival_time = (pygame.time.get_ticks() - start_time) // 1000

        survival_text = font.render("Survival Time: " + str(survival_time), True, white)
        screen.blit(survival_text, [10, 70])

        removed_text = font.render("Ghosts Removed: " + str(ghosts_removed), True, white)
        screen.blit(removed_text, [10, 100])

        if score == bll:
            doNext("Congratulations, you won!",145,all_sprites_list,block_list,monsta_list,pacman_collide,wall_list,gate)

        monsta_hit_list = pygame.sprite.spritecollide(Pacman, monsta_list, False)

        # TODO 6 (Task 4, Parts C and D): replace the instant Game Over below.
        # Touching a ghost should remove it. Game Over should only
        # happen when there are 128 or more ghosts.
        
        if len(monsta_list) >= 128:
            doNext("Game Over", 235,all_sprites_list,block_list,monsta_list,pacman_collide,wall_list,gate, survival_time, ghosts_removed)

        for ghost in monsta_hit_list:
            monsta_list.remove(ghost)
            all_sprites_list.remove(ghost)
            ghosts_removed += 1

            for ghost_list in ghost_instances:
                if ghost in ghost_list:
                    ghost_list.remove(ghost)
                    break
        
       

        # ALL CODE TO DRAW SHOULD GO ABOVE THIS COMMENT

        pygame.display.flip()

        clock.tick(10)

def doNext(message,left,all_sprites_list,block_list,monsta_list,pacman_collide,wall_list,gate,survival_time=0,ghosts_removed=0):
    while True:
        # ALL EVENT PROCESSING SHOULD GO BELOW THIS COMMENT
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()
                if event.key == pygame.K_RETURN:
                    del all_sprites_list
                    del block_list
                    del monsta_list
                    del pacman_collide
                    del wall_list
                    del gate
                    startGame()

        #Grey background
        w = pygame.Surface((400,200))  # the size of your rect
        w.set_alpha(10)                # alpha level
        w.fill((128,128,128))          # this fills the entire surface
        screen.blit(w, (100,200))      # (0,0) are the top-left coordinates

        #Won or lost
        text1=font.render(message, True, white)
        screen.blit(text1, [left, 233])

        

        final_time_text = font.render("Survival Time: " + str(survival_time), True, white)
        screen.blit(final_time_text, [175, 263])

        final_removed_text = font.render("Ghosts Removed: " + str(ghosts_removed), True, white)
        screen.blit(final_removed_text, [175, 293])

        text2=font.render("To play again, press ENTER.", True, white)
        screen.blit(text2, [135, 323])
        
        text3=font.render("To quit, press ESCAPE.", True, white)
        screen.blit(text3, [165, 353])

        pygame.display.flip()

        clock.tick(10)

startGame()

pygame.quit()
