"""
Ryan Tam 407
Jeux de roche papier ciseaux contre l'ordinateur.
Le premier qui gagne 3 fois, gagnera la partie.
"""

import arcade
import random
from game_state import GameState
from attack_animation import AttackAnimation, AttackType

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Roche, papier, ciseaux"


class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.game_state = GameState.NOT_STARTED
        self.player_score = 0
        self.computer_score = 0
        self.player_attack_type = None
        self.player_has_chosen = False

        self.avatar_list = arcade.SpriteList()
        self.attack_list = arcade.SpriteList()
        self.computer_choice_list = arcade.SpriteList()

    def setup(self):
        self.avatar_list = arcade.SpriteList()
        self.attack_list = arcade.SpriteList()
        self.computer_choice_list = arcade.SpriteList()

        player = arcade.Sprite("assets/player.png", 0.55)
        player.center_x, player.center_y = 300, 400
        self.avatar_list.append(player)

        computer = arcade.Sprite("assets/computer.png", 0.5)
        computer.center_x, computer.center_y = 920, 410
        self.avatar_list.append(computer)

        for i, atk in enumerate([AttackType.ROCHE, AttackType.PAPIER, AttackType.CISEAUX]):
            sprite = AttackAnimation(atk)
            sprite.center_x = 150 + (i * 150)
            sprite.center_y = 200
            self.attack_list.append(sprite)

        self.player_score = 0
        self.computer_score = 0
        self.game_state = GameState.NOT_STARTED

    def on_draw(self):
        self.clear()
        self.avatar_list.draw()
        self.attack_list.draw()
        self.computer_choice_list.draw()

        arcade.draw_text("Roche, papier, ciseaux", 420, 650, arcade.color.RED, 30)
        arcade.draw_text(f"Joueur: {self.player_score}", 260, 300, arcade.color.LIGHT_BLUE, 16)
        arcade.draw_text(f"Ordinateur: {self.computer_score}", 860, 295, arcade.color.LIGHT_BLUE, 16)

        for x in [150, 300, 450, 920]:
            arcade.draw_lrbt_rectangle_outline(x - 60, x + 60, 140, 260, arcade.color.WHITE, 3)

        if self.game_state == GameState.NOT_STARTED:
            arcade.draw_text("Appuyer sur 'ESPACE' pour débuter", 420, 400, arcade.color.WHITE, 20)
        elif self.game_state == GameState.ROUND_ACTIVE:
            arcade.draw_text("Appuyer sur une image pour faire une attaque", 355, 400, arcade.color.WHITE, 20)
        elif self.game_state in [GameState.ROUND_DONE, GameState.GAME_OVER]:
            if len(self.computer_choice_list) > 0:
                p_text = self.player_attack_type.name
                c_text = self.computer_choice_list[0].attack_type.name
                arcade.draw_text(f"Joueur: {p_text} | Ordinateur: {c_text}", 600, 500, arcade.color.YELLOW, 25,
                                 anchor_x="center")

            msg = "Appuyer sur 'ESPACE' pour continuer" if self.game_state == GameState.ROUND_DONE else "Appuyer sur 'ESPACE' pour recommencer"
            arcade.draw_text(msg, 420, 400, arcade.color.WHITE, 20)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            if self.game_state == GameState.GAME_OVER:
                self.setup()
            elif self.game_state in [GameState.NOT_STARTED, GameState.ROUND_DONE]:
                self.game_state = GameState.ROUND_ACTIVE
                self.player_has_chosen = False
                self.computer_choice_list.clear()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.game_state == GameState.ROUND_ACTIVE:
            clicked = arcade.get_sprites_at_point((x, y), self.attack_list)
            if clicked:
                self.player_attack_type = clicked[0].attack_type
                self.player_has_chosen = True

    def on_update(self, delta_time):
        for sprite in self.attack_list:
            if hasattr(sprite, 'on_update'):
                sprite.on_update(delta_time)

        for sprite in self.computer_choice_list:
            if hasattr(sprite, 'on_update'):
                sprite.on_update(delta_time)

        if self.game_state == GameState.ROUND_ACTIVE and self.player_has_chosen:
            pc_attack = random.choice(list(AttackType))

            self.computer_choice_list.clear()
            comp_sprite = AttackAnimation(pc_attack)
            comp_sprite.center_x = 920
            comp_sprite.center_y = 200
            self.computer_choice_list.append(comp_sprite)

            if self.player_attack_type != pc_attack:
                if (self.player_attack_type == AttackType.ROCHE and pc_attack == AttackType.CISEAUX) or \
                        (self.player_attack_type == AttackType.PAPIER and pc_attack == AttackType.ROCHE) or \
                        (self.player_attack_type == AttackType.CISEAUX and pc_attack == AttackType.PAPIER):
                    self.player_score += 1
                else:
                    self.computer_score += 1

            if self.player_score == 3 or self.computer_score == 3:
                self.game_state = GameState.GAME_OVER
            else:
                self.game_state = GameState.ROUND_DONE
            self.player_has_chosen = False


def main():
    game = MyGame()
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()