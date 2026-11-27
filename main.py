import os
import random
import sys
import sqlite3

from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QPushButton, QWidget, QMessageBox, QInputDialog
from PySide6.QtMultimedia import QAudioOutput, QMediaMetaData, QMediaPlayer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import Qt, QUrl

from ui.ui_FishMusicPlayer import Ui_MainWindow


class FileButton(QPushButton):
    def __init__(self, parent: QWidget | None, full_path, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)

        self.full_path = full_path


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, volume: float=0.7):
        super().__init__()

        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)
        self.cur_playlist = []
        self.shuffle = False

        self.audio.setVolume(volume)

        self.setupUi(self)

        self.song_name.setWordWrap(True)
        self.artist_name.setWordWrap(True)

        #  Bind actions
        self.exitAction.triggered.connect(self.close)
        self.openFileAction.triggered.connect(self.open_file)
        self.openFolderAction.triggered.connect(self.open_folder)
        self.openPlaylistAction.triggered.connect(self.open_playlist)

        #  Bind buttons
        self.play_pause_btn.clicked.connect(self.play_pause)
        self.move_backwards.clicked.connect(self.rollback)
        self.move_towards.clicked.connect(self.towards)
        self.next_btn.clicked.connect(self.next_song)
        self.prev_btn.clicked.connect(self.prev_song)
        self.shuffle_btn.clicked.connect(self.set_shuffle)

        #  Bind player events
        self.player.metaDataChanged.connect(self.on_meta_changed)
        self.player.positionChanged.connect(self.on_position_changed)

    def set_shuffle(self):
        self.shuffle = not self.shuffle

    def rollback(self):
        self.player.setPosition(max(0, self.player.position() - 5000))

    def towards(self):
        self.player.setPosition(min(self.player.duration(), self.player.position() + 5000))

    def next_song(self):
        song = self.player.source().toLocalFile()
        song_index = -1

        if self.shuffle:
            print("Random Shuffle")
            while (rand_index := random.randint(0, len(self.cur_playlist) - 1)) == self.cur_playlist.index(song):
                continue
            self.player.setSource(QUrl.fromLocalFile(self.cur_playlist[rand_index]))
            self.player.play()
            return

        print(self.cur_playlist)
        if len(self.cur_playlist) >= 2:
            song_index = self.cur_playlist.index(song)
            print(song_index)

            if song_index + 1 > len(self.cur_playlist) - 1:
                next_song = self.cur_playlist[0]
            else:
                next_song = self.cur_playlist[song_index + 1]

            self.player.setSource(QUrl.fromLocalFile(next_song))
            self.player.play()
        else:
            return

    def prev_song(self):
        song = self.player.source().toLocalFile()
        song_index = -1

        if self.shuffle_btn.isChecked():
            self.player.setSource(QUrl.fromLocalFile(self.cur_playlist[random.randint(0, len(self.cur_playlist) - 1)]))
            self.player.play()
            return

        print(self.cur_playlist)
        if len(self.cur_playlist) >= 2:
            song_index = self.cur_playlist.index(song)
            print(song_index)

            if song_index - 1 < 0:
                next_song = self.cur_playlist[-1]
            else:
                next_song = self.cur_playlist[song_index - 1]

            self.player.setSource(QUrl.fromLocalFile(next_song))
            self.player.play()
        else:
            return

    def play_pause(self):
        if self.player.isPlaying():
            self.player.pause()
            self.play_pause_btn.setText('>')
        else:
            self.player.play()
            self.play_pause_btn.setText('||')

    def open_playlist(self):
        name, result = QInputDialog.getText(
            self,
            'Введите название плейлиста',
            'Введите название плейлиста'
        )

        if not result:
            return

        try:
            self.update_playlist_view(name)
            self.playlist_edit.setText(name)
        except:
            QMessageBox.critical(
                self,
                'Ошибка',
                "Такого плейлиста не существует в системе"
            )

    def open_file(self, **kwargs):
        file = ''

        if kwargs.get('show_dialog') is None:
            file, result = QFileDialog.getOpenFileName(
                self,
                "Открыть файл с музыкой",
                "",
                "Аудио файлы (*.mp3 *.wav *.flac *.ogg *.m4a)"
            )

            if not result:
                return

        if kwargs.get('file') is not None:
            file = kwargs['file']

        self.player.setSource(QUrl.fromLocalFile(file))
        self.player.play()
        self.play_pause_btn.setText('||')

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

    def create_playlist(self, name, files):
        conn = sqlite3.connect('./music.fmpl')
        cursor = conn.cursor()

        cursor.execute(
            'CREATE TABLE IF NOT EXISTS playlists (\
                id INTEGER PRIMARY KEY AUTOINCREMENT,\
                name TEXT,\
                files TEXT\
            )'
        )

        conn.commit()

        cursor.execute(
            'INSERT INTO playlists (name, files) VALUES (?, ?)',
            (name, '##'.join(files))
        )

        conn.commit()
        self.playlist_edit.setText(name)

    def get_playlist_files(self, playlist_name):
        conn = sqlite3.connect('./music.fmpl')
        cursor = conn.cursor()

        o = list(cursor.execute('SELECT files FROM playlists WHERE name = ?', (playlist_name,)).fetchone())

        print(*o[0].split('##'), sep='\n')

        return o[0].split('##')

    def open_folder(self):
        folder = QFileDialog.getExistingDirectory(
            self,
            'Открыть папку с музыкой'
        )

        if not os.path.exists(folder):
            return

        music_files = ["mp3", "wav", "flac", "ogg", "m4a"]
        files = [
            os.path.join(folder, f) for f in os.listdir(folder)\
            if os.path.isfile(os.path.join(folder, f)) and f.split('.')[-1] in music_files
        ]

        folder_name = os.path.basename(folder)

        self.create_playlist(folder_name, files)
        self.update_playlist_view(folder_name)
        self.cur_playlist = files

    def update_playlist_view(self, playlist_name):
        files = self.get_playlist_files(playlist_name)
        self.cur_playlist = files

        while self.playlist.count():
            item = self.playlist.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for file in files:
            lb = FileButton(parent=None, full_path=file)
            lb.setText(os.path.basename(file))
            lb.setFlat(True)
            lb.setStyleSheet('FileButton {text-align: left;}')
            lb.clicked.connect(self.open_file_by_button)
            self.playlist.addWidget(lb)

    def open_file_by_button(self):
        s = self.sender()
        file = s.full_path

        self.open_file(show_dialog=False, file=file)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())