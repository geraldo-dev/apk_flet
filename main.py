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
    "Nunca é tarde para começar.",
    "Confie no seu potencial.",
    "Cada erro é uma oportunidade de aprender.",
    "Mantenha o foco e siga em frente.",
    "O sucesso começa com a decisão de tentar.",
    "Você está mais perto do que imagina.",
    "Tenha coragem para enfrentar os desafios.",
    "Seu futuro depende das escolhas que você faz hoje.",
    "Não tenha medo de recomeçar.",
    "A persistência transforma sonhos em realidade.",
    "Faça o seu melhor todos os dias.",
    "Continue acreditando em você!"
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
