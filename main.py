import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PySide6.QtMultimedia import QAudioOutput, QMediaMetaData, QMediaPlayer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import Qt, QUrl

from ui.ui_FishMusicPlayer import Ui_MainWindow


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, volume: float=0.7):
        super().__init__()

        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)

        self.audio.setVolume(volume)

        self.setupUi(self)

        self.song_name.setWordWrap(True)
        self.artist_name.setWordWrap(True)

        #  Bind actions
        self.exitAction.triggered.connect(self.close)
        self.openFileAction.triggered.connect(self.open_file)

        #  Bind player events
        self.player.metaDataChanged.connect(self.on_meta_changed)
        self.player.positionChanged.connect(self.on_position_changed)

    def open_file(self):
        file, result = QFileDialog.getOpenFileName(
            self,
            "Открыть файл с музыкой",
            "",
            "Аудио файлы (*.mp3 *.wav *.flac *.ogg *.m4a)"
        )

        if not result:
            return

        print(file)
        self.player.setSource(QUrl.fromLocalFile(file))
        self.player.play()

    def on_meta_changed(self):
        meta = self.player.metaData()

        title = meta.stringValue(QMediaMetaData.Key.Title) or "Неизвестный трек"
        artist = meta.stringValue(QMediaMetaData.Key.AlbumArtist) or "Неизвестный исполнитель"
        album = meta.stringValue(QMediaMetaData.Key.AlbumTitle) or "Неизвестный альбом"

        self.song_name.setText(title)
        self.artist_name.setText(f"{artist} - {album}")

        cover_image = meta.value(QMediaMetaData.Key.CoverArtImage)
        if not cover_image:
            cover_image = meta.value(QMediaMetaData.Key.ThumbnailImage)

        if isinstance(cover_image, QImage) and not cover_image.isNull():
            pixmap = QPixmap.fromImage(cover_image).scaled(
                150,
                150,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.cover.setPixmap(pixmap)
        else:
            self.cover.clear()
            self.cover.setText("")

    def on_position_changed(self):
        position = self.player.position()

        position_secs = int((position / 1000) % 60)
        position_mins = int(position / 60000)

        if position_mins < 10:
            position_mins = "0" + str(position_mins)
        if position_secs < 10:
            position_secs = "0" + str(position_secs)

        dur_secs = int((self.player.duration() / 1000) % 60)
        dur_mins = int(self.player.duration() / 60000)

        if dur_secs < 10:
            dur_secs = "0" + str(dur_secs)
        if dur_mins < 10:
            dur_mins = "0" + str(dur_mins)

        self.song_duration.setText(f"{position_mins}:{position_secs} - {dur_mins}:{dur_secs}")

        self.songProgress.setValue(round((position / self.player.duration()) * 100))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())