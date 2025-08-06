import flet as ft

def home_view(page: ft.Page) -> ft.View:
    def nav_btn(label, icon, route, disabled=False):
        card_container = ft.Container()

        def on_hover(e):
            card_container.bgcolor = ft.Colors.BLUE_100 if e.data == "true" else ft.Colors.TRANSPARENT
            page.update()

        card_container.content = ft.GestureDetector(
            content=ft.Card(
                content=ft.Container(
                    content=ft.Row([
                        ft.Icon(icon, size=30, color=ft.Colors.BLUE_800 if not disabled else ft.Colors.GREY_600),
                        ft.Text(label, size=20, weight=ft.FontWeight.BOLD)
                    ], alignment=ft.MainAxisAlignment.START, spacing=10),
                    padding=15,
                    bgcolor=ft.Colors.BLUE_50 if not disabled else ft.Colors.GREY_200,
                    border_radius=12
                ),
                elevation=3,
                margin=ft.margin.only(bottom=10)
            ),
            on_tap_down=lambda e: None,  # added dummy handler
            on_tap=None if disabled else lambda e: page.go(route),
            mouse_cursor=ft.MouseCursor.CLICK
        )
        card_container.border_radius = 12
        card_container.bgcolor = ft.Colors.TRANSPARENT
        card_container.on_hover = on_hover

        return card_container

    return ft.View(
        route="/",
        controls=[
            ft.Container(
                content=ft.Text("💪 ByteGym", size=36, weight=ft.FontWeight.W_900, text_align=ft.TextAlign.CENTER),
                padding=20,
                bgcolor=ft.Colors.BLUE_100,
                alignment=ft.alignment.center,
                border_radius=ft.border_radius.only(bottom_left=20, bottom_right=20)
            ),
            ft.Container(
                content=ft.Column([
                    nav_btn("Lessons", ft.Icons.MENU_BOOK, "/lessons"),
                    nav_btn("Battle Mode", ft.Icons.FLASH_ON, "/battle", disabled=True),
                    nav_btn("Code Practice", ft.Icons.TERMINAL, "/practice"),
                    nav_btn("Leaderboard", ft.Icons.LEADERBOARD, "/leaderboard")
                ],
                spacing=20),
                padding=20,
                border_radius=20,
                bgcolor=ft.Colors.WHITE,
                expand=True,
                shadow=ft.BoxShadow(blur_radius=8, color=ft.Colors.GREY_300, offset=ft.Offset(0, 2))
            ),
            ft.Container(
                content=ft.Row([
                    ft.IconButton(
                        icon=ft.Icons.HOME,
                        icon_size=30,
                        on_click=lambda e: page.go("/"),
                        selected=page.route == "/",
                        style=ft.ButtonStyle(color=ft.Colors.BLUE_800 if page.route == "/" else ft.Colors.BLUE_400)
                    ),
                    ft.IconButton(
                        icon=ft.Icons.MENU_BOOK,
                        icon_size=30,
                        on_click=lambda e: page.go("/lessons"),
                        selected=page.route == "/lessons",
                        style=ft.ButtonStyle(color=ft.Colors.BLUE_800 if page.route == "/lessons" else ft.Colors.BLUE_400)
                    ),
                    ft.IconButton(
                        icon=ft.Icons.ACCOUNT_CIRCLE,
                        icon_size=30,
                        on_click=lambda e: page.go("/profile"),
                        selected=page.route == "/profile",
                        style=ft.ButtonStyle(color=ft.Colors.BLUE_800 if page.route == "/profile" else ft.Colors.BLUE_400)
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND),
                padding=15,
                bgcolor=ft.Colors.BLUE_100,
                border_radius=ft.border_radius.only(top_left=20, top_right=20)
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.START,
        padding=0
    )