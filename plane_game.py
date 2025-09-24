import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

class Plane:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 30
        self.speed = 5
        self.angle = 0
        
    def move(self, keys):
        # Move forward
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.x += self.speed * math.cos(math.radians(self.angle))
            self.y -= self.speed * math.sin(math.radians(self.angle))
        
        # Turn left
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.angle += 3
            
        # Turn right
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.angle -= 3
            
        # Keep plane on screen
        if self.x < 0:
            self.x = SCREEN_WIDTH
        elif self.x > SCREEN_WIDTH:
            self.x = 0
        if self.y < 0:
            self.y = SCREEN_HEIGHT
        elif self.y > SCREEN_HEIGHT:
            self.y = 0
    
    def draw(self, screen):
        # Calculate the three points of the triangle (plane)
        center_x = int(self.x)
        center_y = int(self.y)
        
        # Points for the triangle (pointing up when angle is 0)
        points = [
            (center_x, center_y - self.height // 2),  # Nose
            (center_x - self.width // 2, center_y + self.height // 2),  # Left wing
            (center_x + self.width // 2, center_y + self.height // 2)   # Right wing
        ]
        
        # Rotate points around center
        rotated_points = []
        for point in points:
            # Translate to origin
            rel_x = point[0] - center_x
            rel_y = point[1] - center_y
            
            # Rotate
            cos_angle = math.cos(math.radians(self.angle))
            sin_angle = math.sin(math.radians(self.angle))
            
            new_x = rel_x * cos_angle - rel_y * sin_angle
            new_y = rel_x * sin_angle + rel_y * cos_angle
            
            # Translate back
            rotated_points.append((int(new_x + center_x), int(new_y + center_y)))
        
        pygame.draw.polygon(screen, BLUE, rotated_points)
        pygame.draw.polygon(screen, BLACK, rotated_points, 2)

class Obstacle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 30
        self.speed = 2
        
    def update(self):
        self.y += self.speed
        
    def draw(self, screen):
        pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))
        
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Plane Game")
        self.clock = pygame.time.Clock()
        self.plane = Plane(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        self.obstacles = []
        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.obstacle_timer = 0
        
    def spawn_obstacle(self):
        if self.obstacle_timer <= 0:
            x = random.randint(0, SCREEN_WIDTH - 30)
            self.obstacles.append(Obstacle(x, -30))
            self.obstacle_timer = random.randint(30, 90)  # Spawn every 0.5-1.5 seconds
        
    def check_collisions(self):
        for obstacle in self.obstacles:
            # Simple collision detection
            if (abs(self.plane.x - obstacle.x) < (self.plane.width + obstacle.width) // 2 and
                abs(self.plane.y - obstacle.y) < (self.plane.height + obstacle.height) // 2):
                return True
        return False
        
    def run(self):
        running = True
        game_over = False
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and game_over:
                        # Restart game
                        self.plane = Plane(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
                        self.obstacles = []
                        self.score = 0
                        self.obstacle_timer = 0
                        game_over = False
            
            if not game_over:
                # Handle input
                keys = pygame.key.get_pressed()
                self.plane.move(keys)
                
                # Spawn obstacles
                self.spawn_obstacle()
                self.obstacle_timer -= 1
                
                # Update obstacles
                for obstacle in self.obstacles[:]:
                    obstacle.update()
                    if obstacle.is_off_screen():
                        self.obstacles.remove(obstacle)
                        self.score += 10
                
                # Check collisions
                if self.check_collisions():
                    game_over = True
            
            # Draw everything
            self.screen.fill(WHITE)
            
            # Draw plane
            self.plane.draw(self.screen)
            
            # Draw obstacles
            for obstacle in self.obstacles:
                obstacle.draw(self.screen)
            
            # Draw score
            score_text = self.font.render(f"Score: {self.score}", True, BLACK)
            self.screen.blit(score_text, (10, 10))
            
            # Draw game over screen
            if game_over:
                game_over_text = self.font.render("GAME OVER! Press R to restart", True, RED)
                text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                self.screen.blit(game_over_text, text_rect)
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
