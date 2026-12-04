# pyjumpscare

Script em Python feito para brincadeira, pensado para funcionar como "trap" em um botão ou opção de menu e dar susto em alguém. 

Para isso, sorteia uma imagem e um áudio da pasta, exibe a imagem em tela cheia e toca o som no volume máximo. Fecha após o tempo definido (`3.0` segundos por padrão, ou `0` até apertar tecla) ou ao pressionar `Esc`, `Enter` ou `Espaço`.

## Requisitos e pastas

* **Dependência:** `pygame`
* **`Screens/`:** arquivos de imagem `.png`, `.jpg` ou `.jpeg`
* **`Sounds/`:** arquivos de áudio `.wav`

## Estrutura do código

* **`pegar_arq`:** valida as pastas e sorteia uma imagem ou um som
* **`tocar_som`:** inicia o `pygame.mixer` e toca o áudio no volume máximo (`1.0`)
* **`mostrar_tela`:** abre a tela cheia sem cursor, ajusta a imagem, toca o som e encerra pelo tempo ou pelas teclas
* **`main`:** sorteia a mídia e inicia a tela
