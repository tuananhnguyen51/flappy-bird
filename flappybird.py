import pygame
import random
import sys  
import os

dir = os.path.dirname(__file__)

def run_flappy_bird():

    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((400, 600))
    pygame.display.set_caption("Flappy Bird")

    green = (0, 255, 0)
    blue = (0, 0, 255)
    white = (255, 255, 255)
    black = (0, 0, 0)

    clock = pygame.time.Clock()
    running = True

    VELOCITY = 3
    TUBE_WIDTH = 50
    distance_between_tubes = 200
    tube_gap = 130

    tube1_x = 600
    tube2_x = tube1_x + distance_between_tubes
    tube3_x = tube2_x + distance_between_tubes

    tube1_height = random.randint(100, 400)
    tube2_height = random.randint(100, 400)
    tube3_height = random.randint(100, 400)

    bird_x = 100
    bird_y = 300
    bird_width = 35
    bird_height = 35

    BIRD_DROP_VELOCITY = 5
    gravity = 0.5

    score = 0
    font = pygame.font.SysFont("sans", 18)

    tube1_passed = False
    tube2_passed = False
    tube3_passed = False

    pausing = False
    background = pygame.transform.scale(pygame.image.load(os.path.join(dir, "background.png")), (screen.get_width(), screen.get_height()))
    bird_img = pygame.transform.scale(pygame.image.load(os.path.join(dir, "bird.png")), (bird_width, bird_height))
    tube_img = pygame.image.load(os.path.join(dir, "tube.png")).convert_alpha()
    TUBE_SURFACE = pygame.transform.scale(tube_img, (TUBE_WIDTH, 600))
    TUBE_INV_SURFACE = pygame.transform.flip(TUBE_SURFACE, False, True)


    #sfx & music
    pygame.mixer.music.load(os.path.join(dir, 'background_music.mp3'))
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.1)

    jump = pygame.mixer.Sound(os.path.join(dir, 'wing.wav'))
    jump.set_volume(0.4)
    point = pygame.mixer.Sound(os.path.join(dir, 'point.wav'))
    point.set_volume(0.4)
    hit = pygame.mixer.Sound(os.path.join(dir, 'hit.wav'))
    hit.set_volume(0.4)
    die = pygame.mixer.Sound(os.path.join(dir, 'die.wav'))
    die.set_volume(0.4)


    while running:
        clock.tick(60)
        screen.fill(green)
        screen.blit(background, (0, 0))

    #drawing

        #draw tubes
        tube1_rect = screen.blit(TUBE_INV_SURFACE, (tube1_x, 0), (0, 600 - tube1_height, TUBE_WIDTH, tube1_height))
        tube2_rect = screen.blit(TUBE_INV_SURFACE, (tube2_x, 0), (0, 600 - tube2_height, TUBE_WIDTH, tube2_height))
        tube3_rect = screen.blit(TUBE_INV_SURFACE, (tube3_x, 0), (0, 600 - tube3_height, TUBE_WIDTH, tube3_height))

        #draw tube inverse
        tube1_rect_inv = screen.blit(TUBE_SURFACE, (tube1_x, tube1_height + tube_gap), (0, 0, TUBE_WIDTH, screen.get_height() - tube1_height - tube_gap))
        tube2_rect_inv = screen.blit(TUBE_SURFACE, (tube2_x, tube2_height + tube_gap), (0, 0, TUBE_WIDTH, screen.get_height() - tube2_height - tube_gap))
        tube3_rect_inv = screen.blit(TUBE_SURFACE, (tube3_x, tube3_height + tube_gap), (0, 0, TUBE_WIDTH, screen.get_height() - tube3_height - tube_gap))

        #draw bird
        bird_rect = screen.blit(bird_img, (bird_x, bird_y))

        score_text = font.render(f"Score: {score}", True, black)
        screen.blit(score_text, (5, 5))

    #logic
        if not pausing:
            # move tubes
            tube1_x -= VELOCITY
            tube2_x -= VELOCITY
            tube3_x -= VELOCITY
            
            #generate new tubes when they go off screen
            if tube1_x < -TUBE_WIDTH:
                tube1_x = distance_between_tubes * 3
                tube1_height = random.randint(100, 400)
                tube1_passed = False

            if tube2_x < -TUBE_WIDTH:
                tube2_x = distance_between_tubes * 3
                tube2_height = random.randint(100, 400)
                tube2_passed = False

            if tube3_x < -TUBE_WIDTH:
                tube3_x = distance_between_tubes * 3
                tube3_height = random.randint(100, 400)
                tube3_passed = False


            #bird falls
            bird_y += BIRD_DROP_VELOCITY
            BIRD_DROP_VELOCITY += gravity

            #bird collision with ground
            if bird_y > screen.get_height() - bird_height:
                bird_y = screen.get_height() - bird_height
                BIRD_DROP_VELOCITY = 0
                # pausing = true

            #update score
            if tube1_x + TUBE_WIDTH <= bird_x and not tube1_passed:
                score += 1
                tube1_passed = True
                point.play()
            if tube2_x + TUBE_WIDTH <= bird_x and not tube2_passed:
                score += 1
                tube2_passed = True
                point.play()
            if tube3_x + TUBE_WIDTH <= bird_x and not tube3_passed:
                score += 1
                tube3_passed = True
                point.play()

            #check clollision
            for tube in [tube1_rect, tube2_rect, tube3_rect, tube1_rect_inv, tube2_rect_inv, tube3_rect_inv]:
                if bird_rect.colliderect(tube):
                    VELOCITY = 0
                    BIRD_DROP_VELOCITY = 0
                    if not pausing:
                        hit.play()
                    pygame.mixer.music.pause()
                    pausing = True
        else:
            game_over_txt = font.render(f"Game Over, score: {score}", True, black)
            screen.blit(game_over_txt, (100, 300))
            press_space_txt = font.render("press SPACE to restart", True, black)
            screen.blit(press_space_txt, (100, 350))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if pausing:
                        #reset game
                        tube1_x = 600
                        tube2_x = tube1_x + distance_between_tubes
                        tube3_x = tube2_x + distance_between_tubes

                        tube1_height = random.randint(100, 400)
                        tube2_height = random.randint(100, 400)
                        tube3_height = random.randint(100, 400)

                        bird_y = 300
                        BIRD_DROP_VELOCITY = 0

                        score = 0
                        pausing = False
                        VELOCITY = 3

                        pygame.mixer.music.unpause()
                    
                    BIRD_DROP_VELOCITY = 0
                    BIRD_DROP_VELOCITY = -7.5
                    jump.play()


        pygame.display.flip()

    pygame.quit()
    

if __name__ == "__main__":
    run_flappy_bird()
    sys.exit()