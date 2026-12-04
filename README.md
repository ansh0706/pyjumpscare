# pyjumpscare

Script em Python feito para brincadeira, com possibilidade de uso em um botão ou opção de menu como uma forma de "trap" para dar susto em alguém.

## Visão geral

Sorteia uma imagem e um áudio da pasta do script para exibir a imagem em tela cheia enquanto toca o som no volume máximo. Fecha após a duração configurada (`3.0` segundos por padrão, ou `0` para aguardar tecla) ou ao pressionar `Esc`, `Enter` ou `Espaço`.

## Requisitos e pastas

* **Dependência:** `pygame`
* **`Screens/`:** arquivos de imagem `.png`, `.jpg` ou `.jpeg`
* **`Sounds/`:** arquivos de áudio `.wav`

## Estrutura do código

* **`pegar_arq`:** valida as pastas e sorteia uma imagem ou um som
* **`tocar_som`:** inicia o `pygame.mixer` e toca o áudio no volume máximo (`1.0`)
* **`mostrar_tela`:** abre a tela cheia sem cursor, ajusta a imagem, toca o som e encerra pelo tempo ou pelas teclas
* **`main`:** sorteia a mídia e inicia a tela
