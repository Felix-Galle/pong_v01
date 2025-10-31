# main.py

import pygame as pyg
import sys

def main():
    # Initialize Pygame
    pyg.init()
    
    # Window setup
    screen_width, screen_height = 800, 600
    screen = pyg.display.set_mode((screen_width, screen_height))
    pyg.display.set_caption("Pong_v01")

    # Clock for controlling frame rate
    clock = pyg.time.Clock()

    # Main loop
    running = True
    while running:
        for event in pyg.event.get():
            if event.type == pyg.QUIT:
                running = False

        # Fill the screen with a color (RGB)
        screen.fill((30, 30, 30))
        
        """
        YOU ADD THE PONG LOGIC HERE
        """

        # Update the display
        pyg.display.flip()
        clock.tick(60)  # Limit FPS to 60

    # Quit Pygame safely
    pyg.quit()
    sys.exit()

if __name__ == "__main__":
    main()
