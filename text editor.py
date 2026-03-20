import flet as ft

def main(page: ft.Page):

    def update(e):
        texts = text.value
        mataverde = len(texts)
        palabras = texts.strip().split()
        conteoPalabras = len(palabras)
        words.value = f"Words: {conteoPalabras}"
        characters.value = f"characters: {mataverde}"
        page.update()

    def clear(e):
        
        text.value = ""
        words.value = "Words: 0"
        characters.value = "Characters: 0"
        page.update()
 
    words = ft.Text(value="words: 0")
    characters = ft.Text("characters: 0")
    button = ft.Button("clear", on_click=clear)
    text = ft.TextField(multiline=True, on_change=update)

 
    page.add(text, words, characters, button)

ft.run(main=main)