#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import random
import sys
import time
import pygame
from pygame import mixer

# Versão e nome do programa
#============================
nome_prog = "jumpscare"
ver = "1.1"

# Diretório base e pastas de mídia
#==================================
base_dir = os.path.dirname(os.path.abspath(__file__))
pasta_img = os.path.join(base_dir, "Screens")
pasta_som = os.path.join(base_dir, "Sounds")

# Tempo em segundos na tela (0 = até apertar tecla)
#===================================================
duracao = 3.0


# Sorteia um arquivo de imagem ou som
#====================================
def pegar_arq(tipo):
	if tipo == "IMG":
		pasta = pasta_img
		exts = (".png", ".jpg", ".jpeg")
	else:
		pasta = pasta_som
		exts = (".wav",)

	if not os.path.isdir(pasta):
		print(f"[{nome_prog}] Erro: pasta '{pasta}' não existe.")
		sys.exit(1)

	arqs = [f for f in os.listdir(pasta) if f.lower().endswith(exts)]
	if not arqs:
		print(f"[{nome_prog}] Erro: nenhum arquivo válido em '{pasta}'.")
		sys.exit(1)

	escolhido = random.choice(arqs)
	print(f"[{tipo}] {escolhido}")
	return os.path.join(pasta, escolhido)


# Inicializa o mixer e toca o áudio em volume máximo
#====================================================
def tocar_som(arq_som):
	mixer.init()
	som = mixer.Sound(arq_som)
	som.set_volume(1.0)
	som.play()


# Exibe a imagem em tela cheia com áudio sincronizado
#======================================================
def mostrar_tela(arq_img, arq_som):
	pygame.display.init()
	pygame.display.set_caption(f"{nome_prog} v{ver}")

	info = pygame.display.Info()
	larg = info.current_w
	alt = info.current_h

	tela = pygame.display.set_mode((larg, alt), pygame.FULLSCREEN)
	pygame.mouse.set_visible(False)

	fundo = pygame.image.load(arq_img)
	img_red = pygame.transform.smoothscale(fundo.convert(), (larg, alt))
	pos = img_red.get_rect(centerx=larg // 2, centery=alt // 2)

	tocar_som(arq_som)
	inicio = time.monotonic()

	rodando = True
	while rodando:
		tela.fill((0, 0, 0))
		tela.blit(img_red, pos)
		pygame.display.flip()

		if duracao > 0 and (time.monotonic() - inicio) >= duracao:
			rodando = False

		for ev in pygame.event.get():
			if ev.type == pygame.QUIT:
				rodando = False
			elif ev.type == pygame.KEYDOWN:
				if ev.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
					rodando = False

	mixer.quit()
	pygame.quit()


# Fluxo principal do programa
#==============================
def main():
	img = pegar_arq("IMG")
	som = pegar_arq("SND")
	mostrar_tela(img, som)


if __name__ == "__main__":
	main()
