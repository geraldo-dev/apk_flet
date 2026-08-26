import flet as ft
import random

def main(page: ft.Page):

    page.title = "Random phases generator"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.window_width = 360
    page.window_height = 640

    phrases = [
        "Você é capaz de conseguir!",
        "Não desista dos seus objetivos.",
        "Cada dia é uma nova oportunidade.",
        "Acredite em você.",
        "Pequenos passos também são progresso.",
        "Continue, mesmo quando estiver difícil.",
        "Seu esforço de hoje constrói seu amanhã.",
        "Você consegue mais do que imagina.",
    ]

    def generate_random_phrase(e):
        random_phrase.value = random.choice(phrases)
        page.update()

    random_phrase = ft.Text(
        value="", 
        size=20,
        text_align=ft.TextAlign.CENTER,
        expand=True)
    
    generate_button = ft.ElevatedButton(
        content=ft.Text("Generate Random Phrase"),
        on_click=generate_random_phrase)

    page.add(
        ft.Column(
            controls=[
                random_phrase,
                generate_button,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

if __name__ == "__main__":
    ft.run(main)
