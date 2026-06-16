"""
Hangula Gerson - MineOps Scaffold Individual Portfolio
Built with the Flet Python Framework.
"""

import os
import webbrowser

import flet as ft


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")


def asset(name):
    return os.path.join(ASSETS_DIR, name)


PROFILE = {
    "name": "Hangula Gerson",
    "title": "Lead Developer - MineOps Scaffold",
    "course": "Computer Programming I - Semester Project",
    "email": "hangulagerson09@gmail.com",
    "github_name": "Woods-ge",
    "github": "https://github.com/Woods-ge",
    "project": "MineOps Scaffold",
    "summary": (
        "I contributed to MineOps Scaffold as a Lead Developer, working on the "
        "mobile application screens, project documentation, UI/UX planning, "
        "Firebase integration support, testing, and team collaboration."
    ),
}


CONTRIBUTIONS = [
    {
        "label": "Lead Developer",
        "title": "Mobile screen development",
        "body": (
            "Developed and improved the Machine Status, Inspection, Maintenance Logs, "
            "Fleet Management, Inspection Management, and Maintenance Management areas "
            "using JavaScript and React Native."
        ),
        "tags": ["React Native", "JavaScript", "Mobile UI"],
    },
    {
        "label": "Coding Evidence",
        "title": "Machine status and inspection workflows",
        "body": (
            "Worked on screens that help users view machine condition, submit inspection "
            "information, and track maintenance records for safer mine operations."
        ),
        "tags": ["Machine Status", "InspectionScreen", "MaintenanceLogsScreen"],
    },
    {
        "label": "Documentation",
        "title": "Software Requirements Specification support",
        "body": (
            "Contributed to the SRS by helping describe requirements, system behavior, "
            "user needs, and how the app should support real mining safety workflows."
        ),
        "tags": ["SRS", "Requirements", "Technical Writing"],
    },
    {
        "label": "Design",
        "title": "Figma UI/UX participation",
        "body": (
            "Participated in UI/UX design work in Figma, focusing on clear mobile screens, "
            "large touch targets, field-friendly layouts, and safety-focused user flows."
        ),
        "tags": ["Figma", "UI/UX", "Usability"],
    },
    {
        "label": "Integration",
        "title": "Firebase and testing support",
        "body": (
            "Supported Firebase integration and testing so project screens could connect "
            "to real-time app data, authentication, and reliable user workflows."
        ),
        "tags": ["Firebase", "Testing", "Team Collaboration"],
    },
]


PROJECT_DETAILS = [
    "Mine operations safety and coordination mobile application",
    "Built with Expo, React Native, JavaScript, and Firebase",
    "Supports hazard reporting, inspections, machine records, alerts, and emergency response",
    "Uses Firebase Authentication, Firestore, Storage, and real-time listeners",
    "Designed around readable mobile screens for demanding mining environments",
]


SCREENS_WORKED_ON = [
    {
        "name": "Machine Status Screen",
        "detail": (
            "Shows the condition and availability of machines so users can quickly identify "
            "equipment that is active, unavailable, under inspection, or needing attention."
        ),
    },
    {
        "name": "InspectionScreen",
        "detail": (
            "Supports inspection submission by organizing form inputs, required details, "
            "and safety information into a clear mobile workflow."
        ),
    },
    {
        "name": "MaintenanceLogsScreen",
        "detail": (
            "Helps record and review maintenance activities, making it easier to track "
            "machine history and follow up on equipment issues."
        ),
    },
]


CERTIFICATES = [
    {
        "name": "Calculations with Vectors and Matrices",
        "progress": "100% complete",
        "date": "29 April 2026",
        "image": "vectors.png",
    },
    {
        "name": "The How and Why of Writing Functions",
        "progress": "100% complete",
        "date": "29 April 2026",
        "image": "functions.png",
    },
    {
        "name": "MATLAB Onramp",
        "progress": "88% complete",
        "date": "27 April 2026",
        "image": "matlab_onramp.png",
    },
    {
        "name": "Machine Learning Onramp",
        "progress": "100% complete",
        "date": "29 April 2026",
        "image": "machine_learning.png",
    },
]


REFLECTIONS = [
    {
        "title": "What I learned as Lead Developer",
        "body": (
            "This project helped me understand how engineering ideas become useful when "
            "they are translated into clear screens, structured data, and tested workflows."
        ),
    },
    {
        "title": "Why my screens matter",
        "body": (
            "Machine status, inspections, and maintenance logs are important because mine "
            "operations depend on knowing which equipment is safe, available, and properly checked."
        ),
    },
    {
        "title": "How MATLAB supported my growth",
        "body": (
            "The MATLAB courses improved my confidence with vectors, matrices, functions, "
            "and machine learning concepts that support technical problem solving."
        ),
    },
]


BG = "#05070D"
PANEL = "#0B101A"
SURFACE = "#101624"
SURFACE_2 = "#151D2E"
TEXT = "#F4F7FB"
MUTED = "#A6B0C0"
GOLD = "#F4C542"
BLUE = "#5EA1FF"
TEAL = "#35D0C3"
BORDER = "#263247"
GREEN = "#66D07F"


def pad(h=0, v=0):
    return ft.Padding(h, v, h, v)


def radius(value=8):
    return ft.border_radius.all(value)


def line(color=BORDER, width=1):
    return ft.border.all(width, color)


def open_url(url):
    if url:
        webbrowser.open(url)


def small_label(text, color=TEAL):
    return ft.Text(text.upper(), size=11, color=color, weight=ft.FontWeight.W_600)


def title(text, size=28):
    return ft.Text(text, size=size, color=TEXT, weight=ft.FontWeight.BOLD)


def muted(text, size=13):
    return ft.Text(text, size=size, color=MUTED)


def chip(text, color=BLUE):
    return ft.Container(
        content=ft.Text(text, size=11, color=color),
        padding=pad(9, 4),
        border=line(color, 0.7),
        border_radius=radius(6),
        bgcolor="#0A1424",
    )


def card(content, padding=18):
    return ft.Container(
        content=content,
        padding=pad(padding, padding),
        bgcolor=SURFACE,
        border=line(),
        border_radius=radius(8),
    )


def page_header(label, heading, body=None):
    controls = [
        small_label(label),
        title(heading),
        ft.Container(width=44, height=3, bgcolor=GOLD, border_radius=radius(2)),
    ]
    if body:
        controls.append(muted(body, 14))
    return ft.Column(spacing=8, controls=controls)


def image_box(src, height=230, fit=ft.ImageFit.CONTAIN):
    path = asset(src)
    if not os.path.exists(path):
        return ft.Container(
            height=height,
            bgcolor=PANEL,
            border=line("#33445F"),
            border_radius=radius(8),
            alignment=ft.alignment.center,
            content=muted(f"Missing image: {src}"),
        )
    return ft.Container(
        height=height,
        bgcolor=PANEL,
        border=line("#33445F"),
        border_radius=radius(8),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Image(src=path, fit=fit, width=float("inf"), height=height),
    )


def build_home(page):
    profile_path = asset("profile.png")
    profile = ft.Container(
        width=240,
        height=240,
        border_radius=radius(120),
        border=ft.border.all(2, GOLD),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Image(src=profile_path, fit=ft.ImageFit.COVER) if os.path.exists(profile_path) else ft.Icon(ft.Icons.PERSON),
    )

    intro = ft.Column(
        expand=True,
        spacing=15,
        controls=[
            small_label(PROFILE["course"], GOLD),
            title(PROFILE["name"], 46),
            ft.Text(PROFILE["title"], size=18, color=TEAL, weight=ft.FontWeight.W_500),
            muted(PROFILE["summary"], 15),
            ft.Row(
                wrap=True,
                spacing=8,
                run_spacing=8,
                controls=[chip("MineOps Scaffold", GOLD), chip("React Native"), chip("Firebase"), chip("Figma UI/UX")],
            ),
            ft.Row(
                wrap=True,
                spacing=10,
                run_spacing=10,
                controls=[
                    ft.ElevatedButton(
                        "My contributions",
                        icon=ft.Icons.TIMELINE_OUTLINED,
                        bgcolor=GOLD,
                        color=BG,
                        on_click=lambda _: page.go("/contributions"),
                    ),
                    ft.OutlinedButton(
                        "MATLAB certificates",
                        icon=ft.Icons.SCHOOL_OUTLINED,
                        on_click=lambda _: page.go("/certificates"),
                        style=ft.ButtonStyle(side=ft.BorderSide(1, TEAL)),
                    ),
                    ft.OutlinedButton(
                        "GitHub",
                        icon=ft.Icons.CODE,
                        on_click=lambda _: open_url(PROFILE["github"]),
                        style=ft.ButtonStyle(side=ft.BorderSide(1, BLUE)),
                    ),
                ],
            ),
        ],
    )

    return ft.Container(
        expand=True,
        padding=pad(34, 30),
        content=ft.ResponsiveRow(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(col={"xs": 12, "md": 7}, content=intro),
                ft.Container(col={"xs": 12, "md": 5}, alignment=ft.alignment.center, content=profile),
            ],
        ),
    )


def build_project():
    facts = [
        ft.Row(
            spacing=10,
            controls=[
                ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, color=GREEN, size=18),
                ft.Text(item, color=TEXT, size=14),
            ],
        )
        for item in PROJECT_DETAILS
    ]

    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header(
                    "Project Overview",
                    "MineOps Scaffold",
                    "A mining safety and operations mobile application built for reporting, inspections, coordination, and real-time response.",
                ),
                ft.ResponsiveRow(
                    run_spacing=14,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "md": 6},
                            content=card(
                                ft.Column(
                                    spacing=12,
                                    controls=[
                                        title("System purpose", 20),
                                        muted(
                                            "MineOps Scaffold helps mine teams report hazards, manage inspections, view machine information, receive alerts, and keep operational records in one mobile platform.",
                                            14,
                                        ),
                                        *facts,
                                    ],
                                )
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "md": 6},
                            content=card(
                                ft.Column(
                                    spacing=12,
                                    controls=[
                                        title("My role", 20),
                                        muted(
                                            "I served as a Lead Developer and helped turn project requirements into working mobile screens, documentation, and tested workflows.",
                                            14,
                                        ),
                                        chip("Lead Developer", GOLD),
                                        chip("Screen Development", TEAL),
                                        chip("Firebase Support", BLUE),
                                    ],
                                )
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )


def build_contributions():
    items = []
    for item in CONTRIBUTIONS:
        items.append(
            card(
                ft.Column(
                    spacing=10,
                    controls=[
                        small_label(item["label"], GOLD),
                        title(item["title"], 19),
                        muted(item["body"], 13),
                        ft.Row(wrap=True, spacing=8, run_spacing=8, controls=[chip(tag) for tag in item["tags"]]),
                    ],
                )
            )
        )

    screen_cards = [
        ft.Container(
            col={"xs": 12, "md": 4},
            content=card(
                ft.Column(
                    spacing=9,
                    controls=[
                        ft.Icon(ft.Icons.PHONE_ANDROID_OUTLINED, color=TEAL, size=28),
                        title(screen["name"], 17),
                        muted(screen["detail"], 12),
                    ],
                )
            ),
        )
        for screen in SCREENS_WORKED_ON
    ]

    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header(
                    "Individual Evidence",
                    "My project contributions",
                    "These are the parts of MineOps Scaffold that I personally worked on or supported.",
                ),
                ft.Column(spacing=12, controls=items),
                page_header("Coding Focus", "Screens I worked on"),
                ft.ResponsiveRow(run_spacing=14, controls=screen_cards),
            ],
        ),
    )


def build_github():
    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header(
                    "GitHub Evidence",
                    "Repository contribution proof",
                    "The screenshot shows commits authored by Woods-ge on the main branch.",
                ),
                ft.ResponsiveRow(
                    run_spacing=14,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "md": 7},
                            content=image_box("commits.png", 250, ft.ImageFit.CONTAIN),
                        ),
                        ft.Container(
                            col={"xs": 12, "md": 5},
                            content=card(
                                ft.Column(
                                    spacing=12,
                                    controls=[
                                        title("Commit summary", 20),
                                        muted("GitHub username: Woods-ge", 14),
                                        muted("Visible commits: Add files via upload on 8 June 2026 and 14 June 2026.", 14),
                                        muted("These commits support my evidence of project participation and uploaded work.", 14),
                                        ft.OutlinedButton(
                                            "Open GitHub profile",
                                            icon=ft.Icons.OPEN_IN_NEW,
                                            on_click=lambda _: open_url(PROFILE["github"]),
                                            style=ft.ButtonStyle(side=ft.BorderSide(1, BLUE)),
                                        ),
                                    ],
                                )
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )


def build_certificates():
    cert_cards = []
    for cert in CERTIFICATES:
        cert_cards.append(
            ft.Container(
                col={"xs": 12, "md": 6},
                content=card(
                    ft.Column(
                        spacing=12,
                        controls=[
                            image_box(cert["image"], 210, ft.ImageFit.CONTAIN),
                            title(cert["name"], 18),
                            ft.Row(
                                wrap=True,
                                spacing=8,
                                run_spacing=8,
                                controls=[chip(cert["progress"], GREEN), chip(cert["date"], GOLD)],
                            ),
                        ],
                    )
                ),
            )
        )

    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header(
                    "MATLAB Training",
                    "Certificates and progress reports",
                    "These MathWorks courses show my independent learning in MATLAB, functions, matrices, and machine learning.",
                ),
                ft.ResponsiveRow(run_spacing=14, controls=cert_cards),
            ],
        ),
    )


def build_reflection():
    cards = [
        ft.Container(
            col={"xs": 12, "md": 4},
            content=card(
                ft.Column(
                    spacing=10,
                    controls=[
                        ft.Icon(ft.Icons.ARTICLE_OUTLINED, color=GOLD, size=28),
                        title(item["title"], 17),
                        muted(item["body"], 13),
                    ],
                )
            ),
        )
        for item in REFLECTIONS
    ]

    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header(
                    "Reflection",
                    "What this project taught me",
                    "A short personal reflection connecting coding, engineering, documentation, and teamwork.",
                ),
                ft.ResponsiveRow(run_spacing=14, controls=cards),
            ],
        ),
    )


def build_contact():
    contacts = [
        ("Email", PROFILE["email"], ft.Icons.MAIL_OUTLINE),
        ("GitHub", PROFILE["github_name"], ft.Icons.CODE),
        ("Project", PROFILE["project"], ft.Icons.ENGINEERING_OUTLINED),
        ("Role", "Lead Developer", ft.Icons.BADGE_OUTLINED),
    ]

    rows = []
    for label, value, icon in contacts:
        rows.append(
            card(
                ft.Row(
                    spacing=12,
                    controls=[
                        ft.Icon(icon, color=TEAL, size=24),
                        ft.Column(
                            expand=True,
                            spacing=3,
                            controls=[
                                ft.Text(label.upper(), color=MUTED, size=10),
                                ft.Text(value, color=TEXT, size=14, selectable=True),
                            ],
                        ),
                    ],
                ),
                14,
            )
        )

    return ft.Container(
        expand=True,
        padding=pad(34, 28),
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            controls=[
                page_header("Contact", "Get in touch"),
                ft.Column(spacing=12, controls=rows),
            ],
        ),
    )


ROUTES = {
    "/": ("Home", ft.Icons.HOME_OUTLINED, build_home),
    "/project": ("Project", ft.Icons.ENGINEERING_OUTLINED, build_project),
    "/contributions": ("Contributions", ft.Icons.TIMELINE_OUTLINED, build_contributions),
    "/github": ("GitHub", ft.Icons.CODE, build_github),
    "/certificates": ("MATLAB", ft.Icons.SCHOOL_OUTLINED, build_certificates),
    "/reflection": ("Reflection", ft.Icons.ARTICLE_OUTLINED, build_reflection),
    "/contact": ("Contact", ft.Icons.CONTACT_MAIL_OUTLINED, build_contact),
}


def navigation(page):
    buttons = []
    for route, (label, icon, _) in ROUTES.items():
        selected = page.route == route
        buttons.append(
            ft.Container(
                border_radius=radius(8),
                bgcolor=SURFACE_2 if selected else None,
                content=ft.TextButton(
                    content=ft.Row(
                        spacing=10,
                        controls=[
                            ft.Icon(icon, color=GOLD if selected else MUTED, size=20),
                            ft.Text(label, color=TEXT if selected else MUTED, size=13),
                        ],
                    ),
                    on_click=lambda _, target=route: page.go(target),
                ),
            )
        )

    return ft.Container(
        width=220,
        padding=pad(14, 18),
        bgcolor=PANEL,
        border=ft.border.only(right=ft.BorderSide(1, BORDER)),
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("MineOps", color=GOLD, size=22, weight=ft.FontWeight.BOLD),
                muted("Hangula Gerson", 12),
                ft.Divider(color=BORDER),
                *buttons,
            ],
        ),
    )


def main(page: ft.Page):
    page.title = "Hangula Gerson | MineOps Scaffold Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG
    page.padding = 0
    page.window_min_width = 390
    page.window_min_height = 650

    content = ft.Container(expand=True)

    def render(_=None):
        route = page.route if page.route in ROUTES else "/"
        builder = ROUTES[route][2]
        content.content = builder(page) if route == "/" else builder()
        page.controls.clear()
        page.add(
            ft.Row(
                expand=True,
                spacing=0,
                controls=[
                    navigation(page),
                    content,
                ],
            )
        )
        page.update()

    page.on_route_change = render
    render()


if __name__ == "__main__":
    ft.app(target=main)
