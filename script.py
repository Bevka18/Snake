import tkinter as tk
import random


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game (Tkinter)")

        self.width = 600
        self.height = 400
        self.snake_block = 20
        self.snake_speed = 100


        self.canvas = tk.Canvas(root, width=self.width, height=self.height, bg="black")
        self.canvas.pack()

        self.reset_game()


        self.root.bind("<Left>", lambda e: self.set_direction(-self.snake_block, 0))
        self.root.bind("<Right>", lambda e: self.set_direction(self.snake_block, 0))
        self.root.bind("<Up>", lambda e: self.set_direction(0, -self.snake_block))
        self.root.bind("<Down>", lambda e: self.set_direction(0, self.snake_block))
        self.root.bind("c", lambda e: self.reset_game() if self.game_close else None)
        self.root.bind("q", lambda e: self.root.destroy())

        self.game_loop()

    def reset_game(self):
        self.game_over = False
        self.game_close = False
        self.x = self.width / 2
        self.y = self.height / 2
        self.x_change = 0
        self.y_change = 0
        self.snake_list = []
        self.snake_length = 1
        self.create_food()

    def create_food(self):
        self.foodx = round(random.randrange(0, self.width - self.snake_block) / 20.0) * 20
        self.foody = round(random.randrange(0, self.height - self.snake_block) / 20.0) * 20

    def set_direction(self, x, y):

        if (x == -self.x_change and x != 0) or (y == -self.y_change and y != 0):
            return
        self.x_change = x
        self.y_change = y

    def game_loop(self):
        if not self.game_over:
            if not self.game_close:
                self.x += self.x_change
                self.y += self.y_change


                if self.x >= self.width or self.x < 0 or self.y >= self.height or self.y < 0:
                    self.game_close = True


                snake_head = [self.x, self.y]
                self.snake_list.append(snake_head)

                if len(self.snake_list) > self.snake_length:
                    del self.snake_list[0]


                for block in self.snake_list[:-1]:
                    if block == snake_head:
                        self.game_close = True


                if self.x == self.foodx and self.y == self.foody:
                    self.create_food()
                    self.snake_length += 1

                self.draw_elements()
            else:
                self.show_game_over()


            self.root.after(self.snake_speed, self.game_loop)

    def draw_elements(self):
        self.canvas.delete("all")  # Очищення екрана


        self.canvas.create_rectangle(
            self.foodx, self.foody,
            self.foodx + self.snake_block, self.foody + self.snake_block,
            fill="red"
        )


        for block in self.snake_list:
            self.canvas.create_rectangle(
                block[0], block[1],
                block[0] + self.snake_block, block[1] + self.snake_block,
                fill="green"
            )

    def show_game_over(self):
        self.canvas.delete("all")
        self.canvas.create_text(
            self.width / 2, self.height / 2,
            text="Game Over! Q-Quit, C-Play Again",
            fill="red", font=("Arial", 20)
        )

if __name__ == "__main__":
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()