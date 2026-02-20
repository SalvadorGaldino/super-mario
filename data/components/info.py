__author__ = 'justinarmstrong'

import pygame as pg
from .. import setup
from .. import constants as c
from . import flashing_coin


class Character(pg.sprite.Sprite):
    """Classe pai para personagens usados no painel superior"""
    def __init__(self, image):
        super(Character, self).__init__()
        self.image = image
        self.rect = self.image.get_rect()


class OverheadInfo(object):
    """Informações do topo da tela (HUD)"""

    def __init__(self, game_info, state):
        self.sprite_sheet = setup.GFX['text_images']
        self.coin_total = game_info[c.COIN_TOTAL]
        self.time = 401
        self.current_time = 0
        self.total_lives = game_info[c.LIVES]
        self.top_score = game_info[c.TOP_SCORE]
        self.state = state
        self.special_state = None
        self.game_info = game_info

        self.create_image_dict()
        self.create_score_group()
        self.create_info_labels()
        self.create_load_screen_labels()
        self.create_countdown_clock()
        self.create_coin_counter()
        self.create_flashing_coin()
        self.create_mario_image()
        self.create_game_over_label()
        self.create_time_out_label()
        self.create_main_menu_labels()


    def create_image_dict(self):
        self.image_dict = {}
        image_list = []

        # números e letras
        image_list.append(self.get_image(3, 230, 7, 7))
        image_list.append(self.get_image(12, 230, 7, 7))
        image_list.append(self.get_image(19, 230, 7, 7))
        image_list.append(self.get_image(27, 230, 7, 7))
        image_list.append(self.get_image(35, 230, 7, 7))
        image_list.append(self.get_image(43, 230, 7, 7))
        image_list.append(self.get_image(51, 230, 7, 7))
        image_list.append(self.get_image(59, 230, 7, 7))
        image_list.append(self.get_image(67, 230, 7, 7))
        image_list.append(self.get_image(75, 230, 7, 7))

        image_list.append(self.get_image(83, 230, 7, 7))
        image_list.append(self.get_image(91, 230, 7, 7))
        image_list.append(self.get_image(99, 230, 7, 7))
        image_list.append(self.get_image(107, 230, 7, 7))
        image_list.append(self.get_image(115, 230, 7, 7))
        image_list.append(self.get_image(123, 230, 7, 7))

        image_list.append(self.get_image(3, 238, 7, 7))
        image_list.append(self.get_image(11, 238, 7, 7))
        image_list.append(self.get_image(20, 238, 7, 7))
        image_list.append(self.get_image(27, 238, 7, 7))
        image_list.append(self.get_image(35, 238, 7, 7))
        image_list.append(self.get_image(44, 238, 7, 7))
        image_list.append(self.get_image(51, 238, 7, 7))
        image_list.append(self.get_image(59, 238, 7, 7))
        image_list.append(self.get_image(67, 238, 7, 7))
        image_list.append(self.get_image(75, 238, 7, 7))
        image_list.append(self.get_image(83, 238, 7, 7))
        image_list.append(self.get_image(91, 238, 7, 7))
        image_list.append(self.get_image(99, 238, 7, 7))
        image_list.append(self.get_image(108, 238, 7, 7))
        image_list.append(self.get_image(115, 238, 7, 7))
        image_list.append(self.get_image(123, 238, 7, 7))

        image_list.append(self.get_image(3, 246, 7, 7))
        image_list.append(self.get_image(11, 246, 7, 7))
        image_list.append(self.get_image(20, 246, 7, 7))
        image_list.append(self.get_image(27, 246, 7, 7))

        image_list.append(self.get_image(48, 248, 7, 7))
        image_list.append(self.get_image(68, 249, 6, 2))
        image_list.append(self.get_image(75, 247, 6, 6))

        character_string = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ -*'

        for character, image in zip(character_string, image_list):
            self.image_dict[character] = image


    def get_image(self, x, y, width, height):
        image = pg.Surface([width, height])
        rect = image.get_rect()

        image.blit(self.sprite_sheet, (0, 0), (x, y, width, height))
        image.set_colorkey((92, 148, 252))
        image = pg.transform.scale(
            image,
            (int(rect.width * 2.9),
             int(rect.height * 2.9))
        )
        return image


    def create_score_group(self):
        self.score_images = []
        self.create_label(self.score_images, '000000', 75, 55)


    # ===============================
    # HUD EM PORTUGUÊS + NOME FIXO
    # ===============================
    def create_info_labels(self):
        self.player_label = []
        self.world_label = []
        self.time_label = []
        self.stage_label = []

        # NOME FIXO NA HUD
        self.create_label(self.player_label, 'SALVADOR GALDINO', 55, 30)

        # TEXTOS TRADUZIDOS
        self.create_label(self.world_label, 'MUNDO', 450, 30)
        self.create_label(self.time_label, 'TEMPO', 625, 30)
        self.create_label(self.stage_label, '1-1', 472, 55)

        self.label_list = [
            self.player_label,
            self.world_label,
            self.time_label,
            self.stage_label
        ]


    def create_load_screen_labels(self):
        """Tela de carregamento entre fases"""
        world_label = []
        number_label = []

        self.create_label(world_label, 'MUNDO', 280, 200)
        self.create_label(number_label, '1-1', 430, 200)

        self.center_labels = [world_label, number_label]


    def create_main_menu_labels(self):
        """Menu principal traduzido com créditos"""
        player_one_game = []
        player_two_game = []
        top = []
        top_score = []
        credit1 = []
        credit2 = []

        self.create_label(player_one_game, '1 JOGADOR', 272, 360)
        self.create_label(player_two_game, '2 JOGADORES', 272, 405)
        self.create_label(top, 'TOP - ', 290, 465)
        self.create_label(top_score, '000000', 400, 465)

        # Créditos do desenvolvedor
        self.create_label(credit1, 'DESENVOLVIDO POR', 230, 520)
        self.create_label(credit2, 'SALVADOR GALDINO', 230, 550)

        self.main_menu_labels = [
            player_one_game,
            player_two_game,
            top,
            top_score,
            credit1,
            credit2
        ]


    # ===============================
    # FUNÇÕES PADRÃO DO PROJETO
    # ===============================
    def create_label(self, label_list, string, x, y):
        """Cria uma lista de sprites de caracteres para exibir texto na tela"""
        for i, char in enumerate(string):
            if char == ' ':
                continue

            image = self.image_dict.get(char.upper())

            if image:
                rect = image.get_rect()
                rect.x = x + (i * rect.width)
                rect.y = y

                label_list.append(Character(image))
                label_list[-1].rect = rect


    def create_countdown_clock(self):
        """Cria o contador regressivo de tempo"""
        self.time_images = []
        self.time_counter = self.time
        self.create_label(self.time_images, str(self.time_counter), 645, 55)


    def create_coin_counter(self):
        """Cria o contador de moedas"""
        self.coin_count_images = []
        self.create_label(self.coin_count_images,
                          'X' + str(self.coin_total).zfill(2), 338, 55)


    def create_flashing_coin(self):
        """Cria a moeda piscante ao lado do contador"""
        self.flashing_coin = flashing_coin.Coin(310, 53)


    def create_mario_image(self):
        """Cria a imagem de vidas do Mario na tela de carga"""
        self.life_times_image = []
        self.create_label(self.life_times_image,
                          'X  ' + str(self.total_lives), 368, 290)


    def create_game_over_label(self):
        """Cria o label de FIM DE JOGO"""
        self.game_over_label = []
        self.create_label(self.game_over_label, 'FIM DE JOGO', 280, 300)


    def create_time_out_label(self):
        """Cria o label de TEMPO ESGOTADO"""
        self.time_out_label = []
        self.create_label(self.time_out_label, 'TEMPO ESGOTADO', 220, 300)


    def update(self, level_info, *args):
        """Atualiza as informações do HUD"""
        self.current_time = level_info[c.CURRENT_TIME]
        if c.SCORE in level_info:
            self.update_score_images(self.score_images, level_info[c.SCORE])
        if c.COIN_TOTAL in level_info:
            self.update_coin_total(level_info[c.COIN_TOTAL])
        self.flashing_coin.update(self.current_time)
        self.update_count_down_clock()
        self.handle_state_changes()


    def update_score_images(self, images, score):
        """Atualiza o placar na tela"""
        score_string = str(score).zfill(6)
        self.score_images = []
        self.create_label(self.score_images, score_string, 75, 55)


    def update_coin_total(self, total):
        """Atualiza o total de moedas"""
        if self.coin_total != total:
            self.coin_total = total
            self.coin_count_images = []
            self.create_label(self.coin_count_images,
                              'X' + str(self.coin_total).zfill(2), 338, 55)


    def update_count_down_clock(self):
        """Atualiza o relógio regressivo — diminui 1 a cada segundo"""
        if self.state == c.LEVEL:
            if not hasattr(self, 'clock_timer'):
                self.clock_timer = self.current_time

            if (self.current_time - self.clock_timer) >= 1000:
                if self.time > 0:
                    self.time -= 1
                self.clock_timer = self.current_time
                self.time_images = []
                self.create_label(self.time_images, str(self.time), 645, 55)

        elif self.state == c.FAST_COUNT_DOWN:
            # Contagem rápida ao entrar no castelo (soma pontos)
            if not hasattr(self, 'fast_timer'):
                self.fast_timer = self.current_time

            if (self.current_time - self.fast_timer) >= 50:
                if self.time > 0:
                    self.time -= 1
                    self.fast_timer = self.current_time
                    self.time_images = []
                    self.create_label(self.time_images, str(self.time), 645, 55)
                else:
                    self.state = c.END_OF_LEVEL


    def handle_state_changes(self):
        """Placeholder para mudanças de estado adicionais"""
        pass


    def check_if_time_out(self, level_info, mario):
        """Verifica se o tempo acabou"""
        if level_info.get(c.COUNT_DOWN, 1) == 0:
            if mario.state != c.DEATH_JUMP:
                mario.state = c.DEATH_JUMP
                mario.y_vel = -11


    def draw(self, surface):
        """Desenha todos os elementos do HUD na tela"""
        # Labels fixos (nome, mundo, tempo, fase)
        for label in self.label_list:
            for character in label:
                surface.blit(character.image, character.rect)

        # Placar
        for character in self.score_images:
            surface.blit(character.image, character.rect)

        # Contador de moedas
        for character in self.coin_count_images:
            surface.blit(character.image, character.rect)

        # Moeda piscante
        surface.blit(self.flashing_coin.image, self.flashing_coin.rect)

        # Relogio regressivo
        for character in self.time_images:
            surface.blit(character.image, character.rect)

        # Telas especiais
        if self.state == c.LOAD_SCREEN:
            for label in self.center_labels:
                for character in label:
                    surface.blit(character.image, character.rect)
            for character in self.life_times_image:
                surface.blit(character.image, character.rect)

        elif self.state == c.GAME_OVER:
            for character in self.game_over_label:
                surface.blit(character.image, character.rect)

        elif self.state == c.TIME_OUT:
            for character in self.time_out_label:
                surface.blit(character.image, character.rect)

        elif self.state == c.MAIN_MENU:
            for label in self.main_menu_labels:
                for character in label:
                    surface.blit(character.image, character.rect)
