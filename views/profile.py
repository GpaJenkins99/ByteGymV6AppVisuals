import flet as ft

def profile_view(page: ft.Page) -> ft.View:
    from datetime import datetime, timedelta

    today = datetime.today().date()
    last_login_str = page.session.get("last_login")
    streak = int(page.session.get("streak") or 1)

    if last_login_str:
        last_login = datetime.strptime(last_login_str, "%Y-%m-%d").date()
        if (today - last_login).days == 1:
            streak += 1
        elif (today - last_login).days > 1:
            streak = 1
    else:
        streak = 1  # first time user

    # Update session with new streak and today's login date
    page.session.set("streak", streak)
    page.session.set("last_login", today.strftime("%Y-%m-%d"))

    def go_home(e):
        page.go("/")

    def show_snackbar(e):
        page.snack_bar.open()

    def toggle_edit_mode(e):
        page.session.set("editing", not (page.session.get("editing") or False))
        page.update()

    def save_profile(e):
        page.session.set("username", username_field.value)
        page.session.set("avatar", avatar_field.value)
        page.session.set("editing", False)
        page.show_snack_bar(ft.SnackBar(content=ft.Text("Profile updated!")))
        page.update()

    editing = page.session.get("editing") or False
    username = page.session.get("username") or "Adventurer ID: #001"
    avatar_url = page.session.get("avatar") or "https://i.imgur.com/BoN9kdC.png"
    xp = int(page.session.get("xp") or 1450)

    username_field = ft.TextField(label="Username", value=username)
    avatar_field = ft.TextField(label="Avatar Image URL", value=avatar_url)

    back_button = ft.Container(
        content=ft.GestureDetector(
            on_tap=go_home,
            content=ft.Card(
                content=ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.ARROW_BACK, size=30, color=ft.Colors.BLUE_800),
                        ft.Text("Back to Main Menu", size=20, weight=ft.FontWeight.BOLD)
                    ], alignment=ft.MainAxisAlignment.START, spacing=10),
                    padding=15,
                    bgcolor=ft.Colors.BLUE_50,
                    border_radius=12
                ),
                elevation=3,
                margin=ft.margin.only(bottom=10)
            )
        ),
        border_radius=12,
        bgcolor=ft.Colors.TRANSPARENT
    )

    profile_column = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=24
    )

    if editing:
        avatar_preview = ft.CircleAvatar(foreground_image_src=avatar_field.value, radius=50)
        avatar_field.on_change = lambda e: page.update()
        profile_column.controls.extend([
            ft.Text("Edit Profile", size=22, weight=ft.FontWeight.W_600),
            avatar_preview,
            ft.Container(content=avatar_field, expand=True, margin=ft.margin.only(bottom=12)),
            ft.Container(content=username_field, expand=True, margin=ft.margin.only(bottom=12)),
            ft.ElevatedButton("Save Changes", icon=ft.Icons.SAVE, on_click=save_profile, expand=True)
        ])
    else:
        profile_column.controls.extend([
            ft.CircleAvatar(foreground_image_src=avatar_url, radius=50),
            ft.Text(username, size=20, weight=ft.FontWeight.BOLD),
            ft.Text(f"XP: {xp:,}", size=18, color=ft.Colors.BLUE_600),
            ft.Container(
                content=ft.Column([
                    ft.Text(f"🔥 Daily Streak: {streak} day{'s' if streak != 1 else ''}", size=18, color=ft.Colors.RED_400),
                    ft.ProgressBar(value=min(streak / 7, 1.0), width=250, color=ft.Colors.RED),
                    ft.Text("Keep your 7-day streak!", size=14, italic=True)
                ]),
                padding=10,
                margin=ft.margin.only(bottom=16)
            ),
            ft.Container(
                content=ft.Column([
                    ft.Text("XP Progress", size=18),
                    ft.ProgressBar(value=0.65, width=250, color=ft.Colors.BLUE),
                ]),
                padding=10,
                margin=ft.margin.only(bottom=16)
            ),
            ft.Container(
                content=ft.Text("XP Badges", size=20, weight=ft.FontWeight.W_600),
                margin=ft.margin.only(bottom=12)
            ),
            ft.Container(
                content=ft.Row([
                    *(ft.Container(
                        content=ft.Icon(ft.Icons.MILITARY_TECH, color=color),
                        tooltip=tooltip,
                        padding=10
                    ) for xp_req, color, tooltip in [
                        (500, ft.Colors.YELLOW_700, "500 XP Badge"),
                        (1000, ft.Colors.AMBER, "1000 XP Badge"),
                        (1500, ft.Colors.ORANGE, "1500 XP Badge"),
                    ] if xp >= xp_req)
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=12),
                margin=ft.margin.only(bottom=16)
            ),
            ft.ElevatedButton("Edit Profile", icon=ft.Icons.EDIT, on_click=toggle_edit_mode, expand=True),
            ft.Divider(height=30),
            ft.Container(
                content=ft.Text("Achievements", size=22, weight=ft.FontWeight.W_600),
                margin=ft.margin.only(bottom=12)
            ),
            ft.ListTile(leading=ft.Icon(ft.Icons.STAR), title=ft.Text("First Challenge Completed")),
            ft.ListTile(leading=ft.Icon(ft.Icons.FIREPLACE), title=ft.Text("3-Day Streak"))
        ])

    return ft.View(
        route="/profile",
        controls=[
            ft.ListView(
                controls=[
                    ft.Container(
                        content=ft.Column([
                            back_button,
                            ft.Container(
                                content=profile_column,
                                padding=ft.padding.symmetric(horizontal=16, vertical=24),
                                alignment=ft.alignment.top_center,
                            )
                        ])
                    )
                ],
                expand=True,
                padding=0,
                spacing=0
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.START
    )