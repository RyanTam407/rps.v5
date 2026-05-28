import arcade
from enum import Enum


class AttackType(Enum):
    ROCHE = 0
    PAPIER = 1
    CISEAUX = 2


class AttackAnimation(arcade.Sprite):
    ATTACK_SCALE = 0.5
    ANIMATION_SPEED = 3.0

    def __init__(self, attack_type: AttackType):
        super().__init__()
        self.attack_type = attack_type

        if attack_type == AttackType.ROCHE:
            self.textures = [arcade.load_texture("assets/rock.png"), arcade.load_texture("assets/rock-attack.png")]
        elif attack_type == AttackType.PAPIER:
            self.textures = [arcade.load_texture("assets/paper.png"), arcade.load_texture("assets/paper-attack.png")]
        else:
            self.textures = [arcade.load_texture("assets/scissors.png"),
                             arcade.load_texture("assets/scissors-close.png")]

        self.scale = self.ATTACK_SCALE
        self.current_texture = 0
        self.set_texture(self.current_texture)
        self.animation_update_time = 1.0 / self.ANIMATION_SPEED
        self.time_since_last_swap = 0.0

    def on_update(self, delta_time: float = 1 / 60):
        self.time_since_last_swap += delta_time
        if self.time_since_last_swap > self.animation_update_time:
            self.current_texture = (self.current_texture + 1) % len(self.textures)
            self.set_texture(self.current_texture)
            self.time_since_last_swap = 0.0
