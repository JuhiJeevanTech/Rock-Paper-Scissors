"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player quits.

GUI Version using Tkinter
"""

import random
import tkinter as tk
from tkinter import font

def get_computer_choice():
    """Computer randomly selects rock, paper, or scissors"""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(player, computer):
    """Determine the winner of a single round"""
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f0f0")
        
        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.last_player_choice = None
        self.last_computer_choice = None
        
        # Define fonts
        self.title_font = font.Font(family="Arial", size=18, weight="bold")
        self.button_font = font.Font(family="Arial", size=12, weight="bold")
        self.text_font = font.Font(family="Arial", size=11)
        self.score_font = font.Font(family="Arial", size=13, weight="bold")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface"""
        # Title
        title_label = tk.Label(
            self.root,
            text="ROCK PAPER SCISSORS",
            font=self.title_font,
            bg="#f0f0f0",
            fg="#333333"
        )
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = tk.Frame(self.root, bg="#f0f0f0")
        score_frame.pack(pady=15)
        
        self.score_label = tk.Label(
            score_frame,
            text=f"You: {self.player_score}  |  Computer: {self.computer_score}",
            font=self.score_font,
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        self.score_label.pack()
        
        # Game info frame
        info_frame = tk.Frame(self.root, bg="white", relief=tk.SUNKEN, bd=2)
        info_frame.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)
        
        # Your choice display
        self.your_choice_label = tk.Label(
            info_frame,
            text="Your Choice: -",
            font=self.text_font,
            bg="white",
            fg="#2c3e50"
        )
        self.your_choice_label.pack(pady=10, anchor="w", padx=10)
        
        # Computer choice display
        self.computer_choice_label = tk.Label(
            info_frame,
            text="Computer's Choice: -",
            font=self.text_font,
            bg="white",
            fg="#2c3e50"
        )
        self.computer_choice_label.pack(pady=10, anchor="w", padx=10)
        
        # Result display
        self.result_label = tk.Label(
            info_frame,
            text="Result: -",
            font=font.Font(family="Arial", size=12, weight="bold"),
            bg="white",
            fg="#27ae60"
        )
        self.result_label.pack(pady=15, anchor="w", padx=10)
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#f0f0f0")
        buttons_frame.pack(pady=20)
        
        tk.Label(buttons_frame, text="Make Your Choice:", font=self.text_font, bg="#f0f0f0").pack()
        
        # Choice buttons
        choices_frame = tk.Frame(buttons_frame, bg="#f0f0f0")
        choices_frame.pack(pady=10)
        
        rock_button = tk.Button(
            choices_frame,
            text="🪨 Rock",
            font=self.button_font,
            width=8,
            bg="#3498db",
            fg="white",
            command=lambda: self.play("rock")
        )
        rock_button.pack(side=tk.LEFT, padx=5)
        
        paper_button = tk.Button(
            choices_frame,
            text="📄 Paper",
            font=self.button_font,
            width=8,
            bg="#e74c3c",
            fg="white",
            command=lambda: self.play("paper")
        )
        paper_button.pack(side=tk.LEFT, padx=5)
        
        scissors_button = tk.Button(
            choices_frame,
            text="✂️ Scissors",
            font=self.button_font,
            width=8,
            bg="#9b59b6",
            fg="white",
            command=lambda: self.play("scissors")
        )
        scissors_button.pack(side=tk.LEFT, padx=5)
        
        # Reset and Quit buttons frame
        action_frame = tk.Frame(self.root, bg="#f0f0f0")
        action_frame.pack(pady=10)
        
        reset_button = tk.Button(
            action_frame,
            text="Reset Score",
            font=self.button_font,
            width=12,
            bg="#95a5a6",
            fg="white",
            command=self.reset_score
        )
        reset_button.pack(side=tk.LEFT, padx=5)
        
        quit_button = tk.Button(
            action_frame,
            text="Quit",
            font=self.button_font,
            width=12,
            bg="#e74c3c",
            fg="white",
            command=self.root.quit
        )
        quit_button.pack(side=tk.LEFT, padx=5)
    
    def play(self, player_choice):
        """Play a round of the game"""
        computer_choice = get_computer_choice()
        winner = determine_winner(player_choice, computer_choice)
        
        # Update scores
        if winner == "player":
            self.player_score += 1
            result_text = "You Win! 🎉"
            result_color = "#27ae60"
        elif winner == "computer":
            self.computer_score += 1
            result_text = "Computer Wins! 🤖"
            result_color = "#e74c3c"
        else:
            result_text = "It's a Tie! 🤝"
            result_color = "#f39c12"
        
        # Update display
        self.your_choice_label.config(text=f"Your Choice: {player_choice.capitalize()}")
        self.computer_choice_label.config(text=f"Computer's Choice: {computer_choice.capitalize()}")
        self.result_label.config(text=f"Result: {result_text}", fg=result_color)
        self.score_label.config(text=f"You: {self.player_score}  |  Computer: {self.computer_score}")
    
    def reset_score(self):
        """Reset the game score"""
        self.player_score = 0
        self.computer_score = 0
        self.your_choice_label.config(text="Your Choice: -")
        self.computer_choice_label.config(text="Computer's Choice: -")
        self.result_label.config(text="Result: -", fg="#27ae60")
        self.score_label.config(text=f"You: {self.player_score}  |  Computer: {self.computer_score}")


def main():
    root = tk.Tk()
    gui = RockPaperScissorsGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()