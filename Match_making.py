# Card Match Making Game
import pygame as py
import sys
import random

py.init()

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREY = (90, 90, 90)
LIGHTGREY = (200, 200, 200)
MIDGREY = (150, 150, 150)
BLACK = (0, 0, 0)

# Screen dimensions
Height = 600
Width = 800
Running = True

# Card dimensions and grid setup
CardHeight = 120
CardWidth = 100
CardGap = 20
rows, cols = 4, 4
symbols = ["!", "@", "#", "$", "%", "&", "?", "="]

# Ensure we have enough symbols for pairs
Total_grid_width=(CardWidth * cols) + (CardGap * (cols - 1))
Total_grid_height=(CardHeight * rows) + (CardGap * (rows - 1))
start_x=(Width-Total_grid_width) // 2
start_y=(Height-Total_grid_height) // 2

# Pygame setup
icon = py.image.load("Logo.png")
py.display.set_icon(icon)
py.mixer.music.load("bgmusic.mp3")
py.mixer.music.play(-1)
py.display.set_caption("Card Match Making Game")
screen = py.display.set_mode((Width, Height))
font = py.font.Font(None, 60)



class Card:
    # Initialize Varibales
    def __init__(self,x, y,symbols):
        self.x = x
        self.y = y
        self.Width = CardWidth
        self.Height = CardHeight
        self.symbol = symbols
        self.is_flipped = False
        self.is_matched = False
        # Define the rectangle for the card
        self.rect = py.Rect(x, y,CardWidth,CardHeight)

    # Draw the cards
    def draw(self, screen):
        if self.is_flipped or self.is_matched:
            py.draw.rect(screen, MIDGREY, self.rect)
            text = font.render(self.symbol, True, BLACK)
            text_rect = text.get_rect(center=self.rect.center)
            screen.blit(text, text_rect)
        else:
            py.draw.rect(screen, GREY, self.rect)
        py.draw.rect(screen, BLACK, self.rect, 3)

    # Flip the card
    def flip(self):
        if not self.is_matched:
            self.is_flipped = not self.is_flipped

# Create card pairs and shuffle
symbols_pairs = symbols * 2
random.shuffle(symbols_pairs)

# Create card instances
cards = []
index = 0
# Position cards in a grid
for row in range(rows):
    for col in range(cols):
        x = start_x + col * (CardWidth + CardGap)
        y = start_y + row * (CardHeight + CardGap)
        cards.append(Card(x, y, symbols_pairs[index]))
        index += 1

flipped_cards = []
matched_count = 0
flipped_time = 0
score = 0

# Main game loop
while Running:
    screen.fill(LIGHTGREY)

    # Event funtions
    for event in py.event.get():
        if event.type == py.QUIT:
            Running = False
        elif event.type == py.MOUSEBUTTONDOWN:
            pos = py.mouse.get_pos()

            # Check if a card is clicked
            for card in cards:
                if card.rect.collidepoint(pos) and not card.is_flipped and not card.is_matched:
                    if len(flipped_cards) < 2:
                        card.flip()
                        flipped_cards.append(card)
                        if len(flipped_cards) == 2:
                            flipped_time = py.time.get_ticks()
                    break
        
        elif event.type == py.KEYDOWN:
            if event.key == py.K_m:
                if py.mixer.music.get_busy():
                    py.mixer.music.pause()
                else:
                    py.mixer.music.unpause()
            elif event.key == py.K_r:
                # Reset the game
                random.shuffle(symbols_pairs)
                index = 0
                for card in cards:
                    card.symbol = symbols_pairs[index]
                    card.is_flipped = False
                    card.is_matched = False
                    index += 1
                flipped_cards = []
                matched_count = 0
                score = 0
            elif event.key == py.K_ESCAPE:
                Running = False
            elif event.key == py.K_h:
                help_text = [
                    "Instructions:",
                    "Click on cards to flip them.",
                    "Match pairs of cards to score points.",
                    "Press 'M' to mute/unmute music.",
                    "Press 'R' to reset the game.",
                    "Press 'ESC' to exit the game.",
                    "Press 'H' to view this help message."
                ]
                screen.fill(LIGHTGREY)
                for i, line in enumerate(help_text):
                    help_render = font.render(line, True, BLACK)
                    screen.blit(help_render, (50, 50 + i * 40))
                py.display.flip()
                py.time.delay(5000)

    # Check for matches
    if len(flipped_cards) == 2 and py.time.get_ticks() - flipped_time > 500:
        if flipped_cards[0].symbol == flipped_cards[1].symbol:
            flipped_cards[0].is_matched = True
            flipped_cards[1].is_matched = True
            matched_count += 2
            score += 12.5
        else:
            flipped_cards[0].is_flipped = False
            flipped_cards[1].is_flipped = False
        flipped_cards = []

    # Draw all cards
    for card in cards:
        card.draw(screen)
    
    # Check for win condition
    if matched_count == len(cards):
        win_text = font.render("You Win!", True, RED)
        win_rect = win_text.get_rect(center=(Width // 2, Height // 2))
        screen.blit(win_text, win_rect)
    
    score_font=py.font.Font(None, 35)
    score_text = score_font.render(f"Completed: {score}%", True, BLACK)
    screen.blit(score_text, (5,5))

    py.display.flip()
    
py.quit()
sys.exit()