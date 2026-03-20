import flet as ft
import random


def main(page: ft.Page):

    def roll_dice(e):
        images_list = [
            (1,"Imagenes/Unknown-2.jpeg"),
            (2,"Imagenes/Unknown.jpeg"),
            (3,"Imagenes/Unknown-1.jpeg"),
            (4,"Imagenes/Unknown-3.jpeg"),
            (5,"Imagenes/Unknown-4.jpeg"),
            (6,"Imagenes/Unknown-5.jpeg"),
        ]

        number, chosenImage = random.choice(images_list)

        dice_image.src = chosenImage
        result_text.value = f"Dice Number: {number}"
    
        page.update()

    def reset(e):
        dice_image.src = "assets/Imagenes/dice1.jpeg"
        result_text.value = "Dice Number: NONE"

        page.update()

    result_text = ft.Text(value="Dice Number: NONE", size=18)

    dice_image = ft.Image(
        src="assets/Imagenes/dice1.jpeg",
        width=400,
        height=400)
    

    roll_button = ft.ElevatedButton(
        content=ft.Text("Lets Roll it"),
        on_click=roll_dice)
    

    reset_button = ft.OutlinedButton(
        content=ft.Text("Reset Again"),
        on_click=reset)
    

    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(dice_image,
        roll_button,
        reset_button,
        result_text)
    


ft.run(main=main, assets_dir="assets")