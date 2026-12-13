from PySide6 import QtWidgets, QtCore, QtGui, QtQuick
from pathlib import Path
from api import tmdb


class MoviesView(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.modes = ["titles", "icons"]
        self.mode = self.modes[1]

        self.setWindowTitle("Películas")

        self.create_main_layout()
        self.create_poster_layout()
        self.create_title_layout()
        self.create_scroll_areas()

        self.stack.addWidget(self.posters_scroll)
        self.stack.addWidget(self.titles_scroll)
        self.stack.setCurrentWidget(self.posters_scroll)


    def create_main_layout(self):
        main_layout = QtWidgets.QGridLayout(self)

        self.button_back = QtWidgets.QPushButton("Volver")
        main_layout.addWidget(self.button_back, 0, 0)

        self.button_mode = QtWidgets.QPushButton("Vista")
        self.button_mode.clicked.connect(self.set_view)
        main_layout.addWidget(self.button_mode, 0, 2)

        self.button_manadd = QtWidgets.QPushButton("Añadir Manual")
        self.button_manadd.clicked.connect(self.add_db)
        main_layout.addWidget(self.button_manadd, 0, 3)

        self.button_dbadd = QtWidgets.QPushButton("Añadir DB")
        self.button_dbadd.clicked.connect(self.add_db)
        main_layout.addWidget(self.button_dbadd, 0, 4)

        self.search_field = QtWidgets.QLineEdit()
        self.search_field.setPlaceholderText("Buscar...")
        self.search_field.textChanged.connect(self.search_movies)
        main_layout.addWidget(self.search_field, 0, 1)

        self.stack = QtWidgets.QStackedWidget()
        main_layout.addWidget(self.stack, 1, 0, 1, 5)


    """def add_manual(self):"""

    def add_db(self):
        self.search_window = MovieSearchWindow()
        self.search_window.show()


    def create_scroll_areas(self):
        self.posters_scroll = QtWidgets.QScrollArea()
        self.posters_scroll.setWidgetResizable(True)
        self.posters_scroll.setWidget(self.posters_widget)

        self.titles_scroll = QtWidgets.QScrollArea()
        self.titles_scroll.setWidgetResizable(True)
        self.titles_scroll.setWidget(self.titles_widget)


    def create_title_layout(self):
        self.titles_widget = QtWidgets.QWidget()
        self.titles_layout = QtWidgets.QVBoxLayout(self.titles_widget)

        self.title_buttons = []

        for i in range(40):
            title_button = QtWidgets.QPushButton("Godzilla")

            title_button.clicked.connect(
                lambda checked=False, i=i: print(f"Has pulsado la peli {i}")
            )

            self.title_buttons.append(title_button)
            self.titles_layout.addWidget(title_button)


    def create_poster_layout(self):
        self.posters_widget = QtWidgets.QWidget()
        self.poster_layout = QtWidgets.QGridLayout(self.posters_widget)

        project_dir = Path(__file__).resolve().parents[2]
        poster_path = project_dir / "tests" / "godzilla.jpeg"

        self.poster_buttons = []

        for i in range(20):
            poster_button = QtWidgets.QPushButton()
            poster_button.setIcon(QtGui.QIcon(str(poster_path)))
            poster_button.setIconSize(QtCore.QSize(150, 225))
            poster_button.setProperty("title", "Godzilla")
            poster_button.setFixedSize(160, 235)

            poster_button.clicked.connect(
                lambda checked=False, i=i: print(f"Has pulsado la película {i}")
            )

            self.poster_buttons.append(poster_button)
            self.poster_layout.addWidget(poster_button)


    def search_movies(self, text):
        text = text.lower()

        for button in self.title_buttons:
            button.setVisible(text in button.text().lower())

        for button in self.poster_buttons:
            title = button.property("title")
            button.setVisible(text in title.lower())


    def update_posters_layout(self):
        if self.mode == self.modes[1]:
            available_width = self.posters_scroll.viewport().width()
            poster_width = 160

            columns = max(1, available_width // poster_width)

            for i, button in enumerate(self.poster_buttons):
                row = i // columns
                column = i % columns

                self.poster_layout.addWidget(button, row, column)


    def resizeEvent(self, event):
        if self.mode == self.modes[1]:
            super().resizeEvent(event)
            self.update_posters_layout()

    def set_view(self):
        if self.mode == self.modes[0]:
            self.mode = self.modes[1]
            self.stack.setCurrentWidget(self.posters_scroll)
            self.update_posters_layout()

        else:
            self.mode = self.modes[0]
            self.stack.setCurrentWidget(self.titles_scroll)


class MovieSearchWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Buscar películas en TMDB")
        self.resize(600, 500)

        self.create_layout()

    def create_layout(self):
        main_layout = QtWidgets.QVBoxLayout(self)

        self.search_field = QtWidgets.QLineEdit()
        self.search_field.setPlaceholderText("Buscar película...")
        self.search_field.returnPressed.connect(self.search_movies)
        main_layout.addWidget(self.search_field)

        self.results_list = QtWidgets.QListWidget()
        main_layout.addWidget(self.results_list)

    def search_movies(self):
        query = self.search_field.text().strip()

        if not query:
            return

        results = tmdb.search_movies(query)

        self.results_list.clear()

        for movie in results:
            title = movie["title"]
            year = movie.get("release_date", "")[:4]

            item_text = f"{title} ({year})" if year else title
            self.results_list.addItem(item_text)


class MovieDetailView(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.button_back = QtWidgets.QPushButton("Volver")

        self.poster = QtWidgets.QLabel()
        self.poster.setFixedSize(240, 360)
        self.poster.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.poster.setStyleSheet(
            "background-color: #252525; border: 1px solid #444;"
        )

        project_dir = Path(__file__).resolve().parents[2]
        poster_path = project_dir / "tests" / "godzilla.jpeg"

        pixmap = QtGui.QPixmap(str(poster_path))

        if not pixmap.isNull():
            self.poster.setPixmap(
                pixmap.scaled(
                    self.poster.size(),
                    QtCore.Qt.AspectRatioMode.KeepAspectRatio,
                    QtCore.Qt.TransformationMode.SmoothTransformation
                )
            )
        else:
            self.poster.setText("Póster no encontrado")

        self.title = QtWidgets.QLabel("ゴジラ")

        self.alternative_titles = QtWidgets.QLabel(
            "<b>ES: Japón bajo el terror del monstruo</b> <br>"
            "<b>EN: Godzilla</b>"
        )

        self.year = QtWidgets.QLabel("<b>Año:</b> 1954")
        self.duration = QtWidgets.QLabel("<b>Duración:</b> 96 minutos")
        self.country = QtWidgets.QLabel("<b>País:</b> Japón")
        self.director = QtWidgets.QLabel("<b>Director:</b> Ishirō Honda")

        self.cast = QtWidgets.QLabel(
            "<b>Cast:</b> Akira Takarada, Momoko Kōchi, Akihiko Hirata"
        )
        self.cast.setWordWrap(True)

        self.genres = QtWidgets.QLabel(
            "<b>Género:</b> Ciencia ficción, Terror, Kaiju"
        )

        # Notas personales
        notes_title = QtWidgets.QLabel("<b>Notas personales</b>")

        self.notes = QtWidgets.QTextEdit()
        self.notes.setPlaceholderText(
            "Notas..."
        )
        self.notes.setMinimumHeight(120)

        self.title.setStyleSheet("font-size: 28px; font-weight: bold;")
        self.alternative_titles.setStyleSheet("font-size: 14px;")
        self.year.setStyleSheet("font-size: 18px;")
        self.duration.setStyleSheet("font-size: 18px;")
        self.country.setStyleSheet("font-size: 18px;")
        self.director.setStyleSheet("font-size: 18px;")
        self.cast.setStyleSheet("font-size: 18px;")
        self.genres.setStyleSheet("font-size: 18px;")

        # Seguimiento personal
        self.watched = QtWidgets.QCheckBox("Vista")

        self.rating = QtWidgets.QDoubleSpinBox()
        self.rating.setRange(0, 10)
        self.rating.setSingleStep(0.5)
        self.rating.setValue(0)

        # Distribución de la información
        info_layout = QtWidgets.QVBoxLayout()
        info_layout.addWidget(self.title)
        info_layout.addWidget(self.alternative_titles)
        info_layout.addSpacing(15)
        info_layout.addWidget(self.year)
        info_layout.addWidget(self.duration)
        info_layout.addWidget(self.country)
        info_layout.addWidget(self.director)
        info_layout.addWidget(self.cast)
        info_layout.addWidget(self.genres)
        info_layout.addSpacing(15)
        info_layout.addSpacing(15)
        info_layout.addWidget(self.watched)
        info_layout.addWidget(self.rating)
        info_layout.addWidget(self.notes)
        info_layout.addSpacing(15)
        info_layout.addStretch()

        # Póster + información
        content_layout = QtWidgets.QHBoxLayout()
        content_layout.addWidget(
            self.poster,
            alignment=QtCore.Qt.AlignmentFlag.AlignTop |
                    QtCore.Qt.AlignmentFlag.AlignLeft
        )
        content_layout.addSpacing(20)
        content_layout.addLayout(info_layout)
        content_layout.addStretch()

        # Layout principal
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.addWidget(self.button_back)
        main_layout.addLayout(content_layout)