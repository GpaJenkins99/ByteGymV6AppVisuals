import flet as ft
import io
import contextlib

# Sample lessons list (we'll replace with real data later)
lessons = [
    {"title": "📘 Chapter 1: Python Basics"},
    {"title": "🔢 Chapter 2: Data Types"},
    {"title": "🧠 Chapter 3: Control Flow"},
    {"title": "📦 Chapter 4: Functions"},
]

def lessons_view(page: ft.Page) -> ft.View:
    def on_card_click(title):
        def handler(e):
            page.session.set("selected_lesson", title)
            page.go(f"/lesson/{title}")
        return handler

    lesson_cards = [
        ft.Card(
            content=ft.ListTile(
                title=ft.Text(lesson["title"]),
                trailing=ft.Icon(ft.Icons.ARROW_FORWARD),
                on_click=on_card_click(lesson["title"])
            ),
            elevation=2
        )
        for lesson in lessons
    ]

    return ft.View(
        route="/lessons",
        controls=[
            ft.AppBar(title=ft.Text("Lessons"), leading=ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=lambda e: page.go("/"))),
            ft.Column(lesson_cards, scroll=ft.ScrollMode.AUTO)
        ],
        vertical_alignment=ft.MainAxisAlignment.START,
        padding=20
    )


# Placeholder lesson detail view
def lesson_detail_view(page: ft.Page, lesson_title: str) -> ft.View:
    dialog = ft.AlertDialog(title=ft.Text("✅ Correct!"))
    page.dialog = dialog

    page.snack_bar = ft.SnackBar(content=ft.Row([]), show_close_icon=True)

    def on_answer_selected(e):
        if e.control.value == "x = 5":
            message = ft.Text("✅ Correct!", color=ft.Colors.GREEN_900, weight=ft.FontWeight.BOLD)
            bg = ft.Colors.GREEN_100
        else:
            message = ft.Text("❌ Incorrect. Try again.", color=ft.Colors.RED_900, weight=ft.FontWeight.BOLD)
            bg = ft.Colors.RED_100

        page.snack_bar.content.controls.clear()
        page.snack_bar.content.controls.append(message)
        page.snack_bar.bgcolor = bg
        page.snack_bar.open = True
        page.update()

    output_display = ft.Text("", key="code_output", selectable=True, size=14)

    def run_code():
        buffer = io.StringIO()
        output = ""
        try:
            with contextlib.redirect_stdout(buffer):
                exec(page.session.get("code_input") or "", {})
            output = buffer.getvalue()
        except Exception as err:
            output = f"Error: {err}"
        output_display.value = output
        page.update()

    code_input = ft.TextField(
        label="Your code",
        multiline=True,
        min_lines=5,
        max_lines=10,
        expand=True,
        selection_color=ft.Colors.BLUE_100,
        cursor_color=ft.Colors.BLUE_900,
        autofocus=True,
    )

    toolbar = ft.Row([
        ft.ElevatedButton("Copy", on_click=lambda e: page.set_clipboard(code_input.value)),
        ft.ElevatedButton("Paste", on_click=lambda e: setattr(code_input, "value", page.get_clipboard()) or page.update()),
        ft.ElevatedButton("Insert Indent", on_click=lambda e: (
            setattr(code_input, "value", code_input.value + "    "),
            page.session.set("code_input", code_input.value),
            page.update()
        )),
        ft.ElevatedButton("Run Code", on_click=lambda e: run_code())
    ], spacing=10, alignment=ft.MainAxisAlignment.CENTER)

    # --- Start custom bottom pager implementation ---
    current_question = page.session.get("current_question") or 0

    def set_question(index):
        page.session.set("current_question", index)
        page.views.clear()
        page.views.append(lesson_detail_view(page, lesson_title))
        page.update()

    # For the drag-and-drop question, we need a drop_area container
    drop_area = ft.Row([], spacing=10)

    def remove_drop_item(index):
        def inner(e):
            del drop_area.controls[index]
            page.update()
        return inner

    multi_choice_column = ft.Column(
        [
            ft.Checkbox(label=choice, value=False) for choice in [
                "It can include letters",
                "It can include numbers (after the firsqat character)",
                "It can include underscores",
                "It must start with a number"
            ]
        ]
    )

    fill_func = ft.TextField(hint_text="function", width=100)
    fill_msg = ft.TextField(hint_text="message", width=200)

    question_views = [
        ft.Container(
            bgcolor=ft.Colors.BLUE_50,
            border_radius=10,
            padding=20,
            content=ft.Column([
                ft.Text("📘 Python Syntax", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ft.Text("What is the correct syntax to assign the value 5 to a variable named x?", size=16),
                ft.Divider(height=20, color=ft.Colors.BLUE_100),
                ft.RadioGroup(
                    content=ft.Column([
                        ft.Container(
                            content=ft.Radio(value=choice, label=choice),
                            padding=10,
                            border_radius=5,
                            bgcolor=ft.Colors.WHITE,
                            border=ft.border.all(1, ft.Colors.BLUE_100)
                        )
                        for choice in ["x == 5", "x := 5", "x = 5", "x <- 5"]
                    ]),
                    on_change=on_answer_selected
                )
            ])
        ),
        ft.Container(
            bgcolor=ft.Colors.YELLOW_50,
            border_radius=10,
            padding=20,
            content=ft.Column([
                ft.Text("🧩 Print Short Message", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_900),
                ft.Text("Drag and drop to form: print 'Hi!'", size=16),
                ft.Divider(height=20, color=ft.Colors.AMBER_100),
                # Label for drop zone
                ft.Text("Place answer choices here:", size=14, italic=True, color=ft.Colors.AMBER_700),
                # Styled drop target area
                ft.DragTarget(
                    group="code",
                    content=ft.Container(
                        content=drop_area,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_300),
                        border_radius=8,
                        padding=10,
                        height=60
                    ),
                    on_accept=lambda e: (
                        drop_area.controls.append(
                            ft.Container(
                                content=ft.Row([
                                    ft.Text(e.control.data),
                                    ft.IconButton(icon=ft.Icons.CLOSE, on_click=remove_drop_item(len(drop_area.controls)))
                                ]),
                                bgcolor=ft.Colors.GREEN_100 if e.control.data in ["print", "(", "\"Hi!\"", ")"] else ft.Colors.RED_100,
                                padding=10,
                                border_radius=5,
                                border=ft.border.all(1, ft.Colors.AMBER_300),
                                shadow=ft.BoxShadow(blur_radius=2, color=ft.Colors.AMBER_200, offset=ft.Offset(1, 1))
                            )
                        ),
                        page.update()
                    )
                ),
                ft.Row([
                    ft.Draggable(
                        content=ft.Container(
                            content=ft.Text(choice),
                            bgcolor=ft.Colors.AMBER_50,
                            padding=10,
                            border_radius=5,
                            border=ft.border.all(1, ft.Colors.AMBER_200),
                            shadow=ft.BoxShadow(blur_radius=3, color=ft.Colors.AMBER_100, offset=ft.Offset(1, 1))
                        ),
                        data=choice,
                        group="code"
                    ) for choice in ["print", "(", "\"Hi!\"", ")"]
                ], spacing=10, alignment=ft.MainAxisAlignment.START),
                ft.ElevatedButton(
                    "Submit",
                    on_click=lambda e: (
                        page.snack_bar.content.controls.clear(),
                        page.snack_bar.content.controls.append(
                            ft.Text("✅ Correct!" if [c.content.controls[0].value if hasattr(c.content.controls[0], 'value') else c.content.controls[0].text for c in drop_area.controls] == ["print", "(", "\"Hi!\"", ")"] else "❌ Try again.")
                        ),
                        setattr(page.snack_bar, "bgcolor", ft.Colors.GREEN_100 if [c.content.controls[0].value if hasattr(c.content.controls[0], 'value') else c.content.controls[0].text for c in drop_area.controls] == ["print", "(", "\"Hi!\"", ")"] else ft.Colors.RED_100),
                        setattr(page.snack_bar, "open", True),
                        page.update()
                    )
                )
            ])
        ),
        ft.Container(
            bgcolor=ft.Colors.PURPLE_50,
            border_radius=10,
            padding=20,
            content=ft.Column([
        ft.Container(
            content=ft.Column([
                ft.Text(
                    "📝 Multiple Answer Question",
                    size=24,
                    weight=ft.FontWeight.W_900,
                    color=ft.Colors.PURPLE_900,
                    text_align=ft.TextAlign.CENTER
                ),
                ft.Text(
                    "Which of the following are valid rules for naming Python variables?",
                    size=18,
                    italic=True,
                    color=ft.Colors.PURPLE_800,
                    text_align=ft.TextAlign.CENTER
                ),
            ]),
            padding=10,
            bgcolor=ft.Colors.PURPLE_100,
            border_radius=8,
            border=ft.border.all(1, ft.Colors.PURPLE_300),
            margin=ft.Margin(0, 0, 0, 10)
        ),
                ft.Container(
                    content=multi_choice_column,
                    padding=10,
                    bgcolor=ft.Colors.WHITE,
                    border_radius=5,
                    border=ft.border.all(1, ft.Colors.PURPLE_100)
                ),
                ft.ElevatedButton(
                    "Submit",
                    on_click=lambda e: (
                        page.snack_bar.content.controls.clear(),
                        page.snack_bar.content.controls.append(
                            ft.Text(
                                "✅ Correct!" if sorted([
                                    cb.label for cb in multi_choice_column.controls if cb.value
                                ]) == sorted([
                                    "It can include letters",
                                    "It can include numbers (after the first character)",
                                    "It can include underscores"
                                ])
                                else "❌ Try again."
                            )
                        ),
                        setattr(page.snack_bar, "bgcolor", ft.Colors.GREEN_100 if sorted([
                            cb.label for cb in multi_choice_column.controls if cb.value
                        ]) == sorted([
                            "It can include letters",
                            "It can include numbers (after the first character)",
                            "It can include underscores"
                        ]) else ft.Colors.RED_100),
                        setattr(page.snack_bar, "open", True),
                        page.update()
                    )
                )
            ])
        ),
        ft.Container(
            bgcolor=ft.Colors.GREEN_50,
            border_radius=10,
            padding=20,
            content=ft.Column([
                ft.Text("💻 Code Output Question", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_900),
                ft.Text("Write Python code that prints: Hello, Byte Gym!", size=16),
                ft.Divider(height=20, color=ft.Colors.GREEN_100),
                code_input,
                toolbar,
                # "Insert Indent" button removed; now included in toolbar
                # Removed standalone Run Code button here
                ft.Text("Output:", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY),
                ft.Container(
                    content=output_display,
                    padding=10,
                    bgcolor=ft.Colors.BLUE_GREY_50,
                    border_radius=5,
                    border=ft.border.all(1, ft.Colors.BLUE_GREY_200),
                    height=100,
                    alignment=ft.alignment.top_left,
                    expand=True,
                )
            ])
        ),
        # --- Fill in the Blank Question ---
        ft.Container(
            bgcolor=ft.Colors.TEAL_50,
            border_radius=10,
            padding=20,
            content=ft.Column([
                ft.Text("✍️ Fill in the Blank", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.TEAL_900),
                ft.Text("Complete the following print statement:", size=16),
                ft.Divider(height=20, color=ft.Colors.TEAL_100),
                ft.Row([
                    fill_func,
                    ft.Text("("),
                    fill_msg,
                    ft.Text(")")
                ], spacing=10),
                ft.ElevatedButton(
                    "Submit",
                    on_click=lambda e: (
                        page.snack_bar.content.controls.clear(),
                        page.snack_bar.content.controls.append(
                            ft.Text(
                                "✅ Correct!" if (
                                    fill_func.value.strip() == "print" and
                                    fill_msg.value.strip() == "\"Hello, World!\""
                                ) else "❌ Try again."
                            )
                        ),
                        setattr(page.snack_bar, "bgcolor", ft.Colors.GREEN_100 if (
                            fill_func.value.strip() == "print" and
                            fill_msg.value.strip() == "\"Hello, World!\""
                        ) else ft.Colors.RED_100),
                        setattr(page.snack_bar, "open", True),
                        page.update()
                    )
                )
            ])
        )
    ]

    def update_code_input(e):
        page.session.set("code_input", code_input.value)
    code_input.on_change = update_code_input

    nav_buttons = ft.Row(
        [
            ft.ElevatedButton(
                icon=ft.Icon(name=ft.Icons.ARROW_BACK),
                text="Previous",
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.BLUE_100,
                    color=ft.Colors.BLUE_900,
                    shape=ft.RoundedRectangleBorder(radius=8),
                    padding=10
                ),
                scale=1.0,
                animate_scale=ft.Animation(200, "easeInOut"),
                on_hover=lambda e: setattr(e.control, "scale", 1.05) if e.data == "true" else setattr(e.control, "scale", 1.0),
                on_click=lambda e: set_question(max(current_question - 1, 0))
            ),
            ft.Text(f"Question {current_question + 1} of {len(question_views)}", size=16, weight=ft.FontWeight.BOLD),
            ft.ElevatedButton(
                icon=ft.Icon(name=ft.Icons.ARROW_FORWARD),
                text="Next",
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.BLUE_100,
                    color=ft.Colors.BLUE_900,
                    shape=ft.RoundedRectangleBorder(radius=8),
                    padding=10
                ),
                scale=1.0,
                animate_scale=ft.Animation(200, "easeInOut"),
                on_hover=lambda e: setattr(e.control, "scale", 1.05) if e.data == "true" else setattr(e.control, "scale", 1.0),
                on_click=lambda e: set_question(min(current_question + 1, len(question_views) - 1))
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20
    )

    return ft.View(
        route=f"/lesson/{lesson_title}",
        controls=[
            page.snack_bar,
            dialog,
            ft.AppBar(
                title=ft.Text(lesson_title),
                leading=ft.Row([
                    ft.IconButton(icon=ft.Icons.HOME, tooltip="Home", on_click=lambda e: page.go("/")),
                    ft.IconButton(icon=ft.Icons.ARROW_BACK, tooltip="Lessons", on_click=lambda e: page.go("/lessons"))
                ])
            ),
            ft.AnimatedSwitcher(
                content=question_views[current_question],
                transition=ft.AnimatedSwitcherTransition.SCALE,
                duration=800
            ),
            nav_buttons
        ]
    )