import random
import flet as ft

challenge_bank = [
    {
        "description": "Write a function `is_even(n)` that returns True if `n` is even.",
        "starter_code": "def is_even(n):\n    # your code here",
        "expected_output": "True",
        "test_code": "print(is_even(4))",
        "difficulty": "Easy",
        "hint": "Use the modulus operator (%) to check for even numbers."
    },
    {
        "description": "Write a function `reverse_string(s)` that returns the string reversed.",
        "starter_code": "def reverse_string(s):\n    # your code here",
        "expected_output": "cba",
        "test_code": "print(reverse_string('abc'))",
        "difficulty": "Easy",
        "hint": "Use slicing with [::-1] to reverse a string."
    },
    {
        "description": "Write a function `fizz_buzz(n)` that prints numbers from 1 to n, but for multiples of 3 print 'Fizz', for 5 print 'Buzz', and for both print 'FizzBuzz'.",
        "starter_code": "def fizz_buzz(n):\n    # your code here",
        "expected_output": "1\n2\nFizz\n4\nBuzz\n",
        "test_code": "fizz_buzz(5)",
        "difficulty": "Medium",
        "hint": "Use if-elif-else statements and the modulus operator to check divisibility."
    },
    {
        "description": "Write a function `factorial(n)` that returns the factorial of a number.",
        "starter_code": "def factorial(n):\n    # your code here",
        "expected_output": "120",
        "test_code": "print(factorial(5))",
        "difficulty": "Medium",
        "hint": "Use recursion or a loop to multiply numbers from 1 to n."
    },
    {
        "description": "Write a function `is_prime(n)` that returns True if `n` is a prime number.",
        "starter_code": "def is_prime(n):\n    # your code here",
        "expected_output": "True",
        "test_code": "print(is_prime(7))",
        "difficulty": "Hard",
        "hint": "Check divisibility from 2 up to the square root of n."
    }
]

challenge_data = None

def practice_view(page: ft.Page):
    page.clean()
    page.title = "Code Practice"

    async def go_home(e):
        page.go("/")

    # Updated top navigation row with modern styling
    top_nav = ft.Container(
        content=ft.Row(
            [
                ft.IconButton(icon=ft.Icons.HOME, tooltip="Home", on_click=go_home),
                ft.Text("Code Practice Zone", size=26, weight="bold", color="blue600"),
            ],
            alignment=ft.MainAxisAlignment.START,
            spacing=10
        ),
        padding=ft.Padding(10, 10, 10, 10),
        bgcolor="blue100",
        border_radius=8
    )

    # Consistent title and instructions styling with added color and padding
    title = ft.Container(
        content=ft.Text("🧠 Code Practice Zone", size=28, weight="bold", color="blue700"),
        padding=ft.Padding(0, 10, 0, 0)
    )
    instructions = ft.Container(
        content=ft.Text(
            "Type your Python code below and click ▶ Run Code to test it out!",
            size=16,
            italic=True,
            color="gray600"
        ),
        padding=ft.Padding(0, 0, 0, 20)
    )

    async def paste_clipboard(e):
        clip = await page.get_clipboard()
        code_input.value = clip
        page.update()

    code_input = ft.TextField(
        label="Your code",
        multiline=True,
        min_lines=10,
        max_lines=20,
        expand=True,
        border_color="gray400",
        focused_border_color="blue400",
        border_radius=8,
    )

    # New challenge description and difficulty UI elements
    challenge_description_text = ft.Text(value="", size=14, color="black", weight="bold", max_lines=4, overflow="ellipsis")
    challenge_difficulty_text = ft.Text(value="", size=12, color="gray600", italic=True)

    hints_box = ft.Text(value="", size=14, color="gray600")

    def update_hint(e):
        code = code_input.value.lower()
        if "print" in code:
            hints_box.value = "💡 Hint: print() outputs text or variables."
        elif "for" in code:
            hints_box.value = "💡 Hint: for loops let you repeat actions."
        elif "if" in code:
            hints_box.value = "💡 Hint: if statements let you run code conditionally."
        elif "def" in code:
            hints_box.value = "💡 Hint: def defines a function. Functions help organize reusable code."
        elif "input" in code:
            hints_box.value = "💡 Hint: input() gets user input as a string."
        else:
            hints_box.value = ""
        page.update()

    code_input.on_change = update_hint

    challenge_mode = ft.Switch(label="", value=False)

    expected_output_text = ft.Text(value="", size=14, color="blue600", italic=True)

    def toggle_challenge_display(e):
        global challenge_data
        if challenge_mode.value:
            challenge_data = random.choice(challenge_bank)
            challenge_mode.label = "Challenge Mode"
            challenge_description_text.value = f"📘 {challenge_data['description']}"
            challenge_difficulty_text.value = f"🏷️ Difficulty: {challenge_data['difficulty']}"
            code_input.value = challenge_data["starter_code"]
            expected_output_text.value = f"🧪 Expected Output: {challenge_data['expected_output']}"
            hints_box.value = f"💡 Hint: {challenge_data['hint']}"
        else:
            challenge_mode.label = "Challenge Mode"
            challenge_description_text.value = ""
            challenge_difficulty_text.value = ""
            code_input.value = ""
            expected_output_text.value = ""
            hints_box.value = ""
            challenge_data = None
        page.update()

    challenge_mode.on_change = toggle_challenge_display

    async def run_code(e):
        import io, contextlib
        buffer = io.StringIO()
        COMMON_ERRORS = {
            "SyntaxError": "Check your code for missing colons, parentheses, or indentations.",
            "NameError": "You might be using a variable before defining it.",
            "TypeError": "You're using a function or operator with the wrong data type."
        }

        try:
            if not code_input.value.strip():
                output_display.content.value = "Please enter some code to run."
                output_display.bgcolor = "#fff3cd"
            else:
                exec_code = code_input.value
                with contextlib.redirect_stdout(buffer):
                    exec(exec_code, {})
                output = buffer.getvalue()
                if challenge_mode.value and expected_output_text.value:
                    if output.strip() == challenge_data["expected_output"]:
                        output_display.content.value = "✅ Correct!"
                        output_display.bgcolor = "#d4edda"
                    else:
                        output_display.content.value = f"❌ Try again.\nExpected: {challenge_data['expected_output']}"
                        output_display.bgcolor = "#f8d7da"
                else:
                    output_display.content.value = output
                    output_display.bgcolor = "#f0f0f0"
        except Exception as err:
            err_type = type(err).__name__
            explanation = COMMON_ERRORS.get(err_type, "")
            output_display.content.value = f"Error: {err_type} — {err}\n\n💡 {explanation}"
            output_display.bgcolor = "#f8d7da"
        page.update()
        page.scroll_to(output_display)

    output_display = ft.Container(
        content=ft.Text(value="", selectable=True),
        bgcolor="#f0f0f0",
        padding=10,
        border_radius=8,
        expand=True,
        height=150,
        alignment=ft.alignment.top_left,
        border=ft.border.all(1, "gray300"),
        shadow=ft.BoxShadow(blur_radius=5, color="black12")
    )

    # Group challenge_mode, challenge_description_text, challenge_difficulty_text, expected_output_text, and hints_box inside a distinct container
    challenge_controls = ft.Container(
        padding=10,
        bgcolor="blue50",
        border_radius=8,
        content=ft.Column([
            challenge_mode,
            challenge_description_text,
            challenge_difficulty_text,
            expected_output_text,
            hints_box
        ], tight=True)
    )

    # Styled container for main content area with card-style background
    content_container = ft.Container(
        margin=ft.margin.symmetric(horizontal=10),
        padding=25,
        bgcolor="white",
        border_radius=12,
        shadow=ft.BoxShadow(blur_radius=10, color="black12", offset=ft.Offset(0, 4)),
        content=ft.Column([
            title,
            instructions,
            challenge_controls,
            code_input,
            ft.Row(
                [
                    ft.IconButton(icon=ft.Icons.CONTENT_COPY, tooltip="Copy code", on_click=lambda e: page.set_clipboard(code_input.value) or page.update()),
                    ft.IconButton(icon=ft.Icons.CONTENT_PASTE, tooltip="Paste code", on_click=paste_clipboard),
                    ft.ElevatedButton("⎵ Indent", tooltip="Insert tab space", on_click=lambda e: setattr(code_input, 'value', code_input.value + "    ") or page.update(), style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))),
                    ft.ElevatedButton("▶ Run Code", tooltip="Execute your code", on_click=run_code, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8))),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10
            ),
            ft.Container(
                content=ft.Text("Output:", size=16, weight="bold", color="blue800"),
                padding=ft.Padding(0, 20, 0, 5)
            ),
            output_display,
        ],
        scroll=ft.ScrollMode.AUTO,
        spacing=15,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

    return ft.View(
        "/practice",
        controls=[
            ft.Column([
                top_nav,
                ft.Container(content=content_container, alignment=ft.alignment.center),
            ],
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
            spacing=20)
        ]
    )