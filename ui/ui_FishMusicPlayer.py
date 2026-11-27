# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FishMusicPlayer.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QButtonGroup, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QPushButton, QScrollArea, QSizePolicy,
    QSlider, QSpacerItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(655, 524)
        self.openFileAction = QAction(MainWindow)
        self.openFileAction.setObjectName(u"openFileAction")
        icon = QIcon()
        iconThemeName = u"document-open"
        if QIcon.hasThemeIcon(iconThemeName):
            icon = QIcon.fromTheme(iconThemeName)
        else:
            icon.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.openFileAction.setIcon(icon)
        self.openFolderAction = QAction(MainWindow)
        self.openFolderAction.setObjectName(u"openFolderAction")
        icon1 = QIcon()
        iconThemeName = u"folder"
        if QIcon.hasThemeIcon(iconThemeName):
            icon1 = QIcon.fromTheme(iconThemeName)
        else:
            icon1.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.openFolderAction.setIcon(icon1)
        self.addFileToPlaylist = QAction(MainWindow)
        self.addFileToPlaylist.setObjectName(u"addFileToPlaylist")
        icon2 = QIcon()
        iconThemeName = u"emblem-favorite"
        if QIcon.hasThemeIcon(iconThemeName):
            icon2 = QIcon.fromTheme(iconThemeName)
        else:
            icon2.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.addFileToPlaylist.setIcon(icon2)
        self.addFolderToPlaylist = QAction(MainWindow)
        self.addFolderToPlaylist.setObjectName(u"addFolderToPlaylist")
        self.addFolderToPlaylist.setIcon(icon2)
        self.openFolderAsPlaylist = QAction(MainWindow)
        self.openFolderAsPlaylist.setObjectName(u"openFolderAsPlaylist")
        icon3 = QIcon()
        iconThemeName = u"folder-open"
        if QIcon.hasThemeIcon(iconThemeName):
            icon3 = QIcon.fromTheme(iconThemeName)
        else:
            icon3.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.openFolderAsPlaylist.setIcon(icon3)
        self.newPlaylistAction = QAction(MainWindow)
        self.newPlaylistAction.setObjectName(u"newPlaylistAction")
        icon4 = QIcon()
        iconThemeName = u"document-new"
        if QIcon.hasThemeIcon(iconThemeName):
            icon4 = QIcon.fromTheme(iconThemeName)
        else:
            icon4.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.newPlaylistAction.setIcon(icon4)
        self.savePlaylistAction = QAction(MainWindow)
        self.savePlaylistAction.setObjectName(u"savePlaylistAction")
        icon5 = QIcon()
        iconThemeName = u"document-save"
        if QIcon.hasThemeIcon(iconThemeName):
            icon5 = QIcon.fromTheme(iconThemeName)
        else:
            icon5.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.savePlaylistAction.setIcon(icon5)
        self.openPlaylistAction = QAction(MainWindow)
        self.openPlaylistAction.setObjectName(u"openPlaylistAction")
        self.openPlaylistAction.setIcon(icon)
        self.licenseAction = QAction(MainWindow)
        self.licenseAction.setObjectName(u"licenseAction")
        icon6 = QIcon()
        iconThemeName = u"dialog-information"
        if QIcon.hasThemeIcon(iconThemeName):
            icon6 = QIcon.fromTheme(iconThemeName)
        else:
            icon6.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.licenseAction.setIcon(icon6)
        self.developersAction = QAction(MainWindow)
        self.developersAction.setObjectName(u"developersAction")
        icon7 = QIcon()
        iconThemeName = u"preferences-other"
        if QIcon.hasThemeIcon(iconThemeName):
            icon7 = QIcon.fromTheme(iconThemeName)
        else:
            icon7.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.developersAction.setIcon(icon7)
        self.manualAction = QAction(MainWindow)
        self.manualAction.setObjectName(u"manualAction")
        icon8 = QIcon()
        iconThemeName = u"help-about"
        if QIcon.hasThemeIcon(iconThemeName):
            icon8 = QIcon.fromTheme(iconThemeName)
        else:
            icon8.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.manualAction.setIcon(icon8)
        self.exitAction = QAction(MainWindow)
        self.exitAction.setObjectName(u"exitAction")
        icon9 = QIcon()
        iconThemeName = u"application-exit"
        if QIcon.hasThemeIcon(iconThemeName):
            icon9 = QIcon.fromTheme(iconThemeName)
        else:
            icon9.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.exitAction.setIcon(icon9)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.title = QLabel(self.centralwidget)
        self.title.setObjectName(u"title")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title.sizePolicy().hasHeightForWidth())
        self.title.setSizePolicy(sizePolicy)
        self.title.setMinimumSize(QSize(0, 40))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.title.setFont(font)
        self.title.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.title)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.playlist_layout = QVBoxLayout()
        self.playlist_layout.setObjectName(u"playlist_layout")
        self.platlist_edit = QLineEdit(self.centralwidget)
        self.platlist_edit.setObjectName(u"platlist_edit")
        self.platlist_edit.setAlignment(Qt.AlignCenter)

        self.playlist_layout.addWidget(self.platlist_edit)

        self.scrollArea = QScrollArea(self.centralwidget)
        self.scrollArea.setObjectName(u"scrollArea")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.scrollArea.sizePolicy().hasHeightForWidth())
        self.scrollArea.setSizePolicy(sizePolicy1)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 310, 367))
        self.verticalLayout_4 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.playlist = QVBoxLayout()
        self.playlist.setObjectName(u"playlist")

        self.verticalLayout_4.addLayout(self.playlist)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.playlist_layout.addWidget(self.scrollArea)

        self.playlist_buttons_layout = QHBoxLayout()
        self.playlist_buttons_layout.setObjectName(u"playlist_buttons_layout")
        self.shuffle_btn = QPushButton(self.centralwidget)
        self.playlist_buttons_group = QButtonGroup(MainWindow)
        self.playlist_buttons_group.setObjectName(u"playlist_buttons_group")
        self.playlist_buttons_group.setExclusive(False)
        self.playlist_buttons_group.addButton(self.shuffle_btn)
        self.shuffle_btn.setObjectName(u"shuffle_btn")
        icon10 = QIcon()
        iconThemeName = u"media-playlist-repeat"
        if QIcon.hasThemeIcon(iconThemeName):
            icon10 = QIcon.fromTheme(iconThemeName)
        else:
            icon10.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.shuffle_btn.setIcon(icon10)
        self.shuffle_btn.setCheckable(True)
        self.shuffle_btn.setAutoRepeat(True)
        self.shuffle_btn.setAutoExclusive(False)
        self.shuffle_btn.setFlat(False)

        self.playlist_buttons_layout.addWidget(self.shuffle_btn)

        self.repeat_btn = QPushButton(self.centralwidget)
        self.playlist_buttons_group.addButton(self.repeat_btn)
        self.repeat_btn.setObjectName(u"repeat_btn")
        icon11 = QIcon()
        iconThemeName = u"media-playlist-shuffle"
        if QIcon.hasThemeIcon(iconThemeName):
            icon11 = QIcon.fromTheme(iconThemeName)
        else:
            icon11.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.repeat_btn.setIcon(icon11)
        self.repeat_btn.setCheckable(True)
        self.repeat_btn.setAutoRepeat(True)
        self.repeat_btn.setAutoExclusive(False)
        self.repeat_btn.setFlat(False)

        self.playlist_buttons_layout.addWidget(self.repeat_btn)


        self.playlist_layout.addLayout(self.playlist_buttons_layout)


        self.horizontalLayout.addLayout(self.playlist_layout)

        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy2)
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_2)

        self.cover = QLabel(self.frame)
        self.cover.setObjectName(u"cover")
        self.cover.setAlignment(Qt.AlignCenter)

        self.verticalLayout_5.addWidget(self.cover)

        self.song_name = QLabel(self.frame)
        self.song_name.setObjectName(u"song_name")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.song_name.sizePolicy().hasHeightForWidth())
        self.song_name.setSizePolicy(sizePolicy3)
        font1 = QFont()
        font1.setPointSize(17)
        font1.setBold(True)
        self.song_name.setFont(font1)
        self.song_name.setAlignment(Qt.AlignCenter)

        self.verticalLayout_5.addWidget(self.song_name)

        self.artist_name = QLabel(self.frame)
        self.artist_name.setObjectName(u"artist_name")
        sizePolicy3.setHeightForWidth(self.artist_name.sizePolicy().hasHeightForWidth())
        self.artist_name.setSizePolicy(sizePolicy3)
        font2 = QFont()
        font2.setPointSize(10)
        font2.setBold(False)
        self.artist_name.setFont(font2)
        self.artist_name.setAlignment(Qt.AlignCenter)

        self.verticalLayout_5.addWidget(self.artist_name)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        sizePolicy3.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy3)
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.song_duration = QLabel(self.frame_2)
        self.song_duration.setObjectName(u"song_duration")

        self.horizontalLayout_2.addWidget(self.song_duration)

        self.songProgress = QSlider(self.frame_2)
        self.songProgress.setObjectName(u"songProgress")
        self.songProgress.setOrientation(Qt.Horizontal)

        self.horizontalLayout_2.addWidget(self.songProgress)


        self.horizontalLayout_3.addLayout(self.horizontalLayout_2)


        self.verticalLayout_5.addWidget(self.frame_2)


        self.verticalLayout_6.addLayout(self.verticalLayout_5)

        self.control_buttons_layout = QHBoxLayout()
        self.control_buttons_layout.setObjectName(u"control_buttons_layout")
        self.prev_btn = QPushButton(self.frame)
        self.control_buttons_group = QButtonGroup(MainWindow)
        self.control_buttons_group.setObjectName(u"control_buttons_group")
        self.control_buttons_group.addButton(self.prev_btn)
        self.prev_btn.setObjectName(u"prev_btn")
        icon12 = QIcon()
        iconThemeName = u"media-skip-backward"
        if QIcon.hasThemeIcon(iconThemeName):
            icon12 = QIcon.fromTheme(iconThemeName)
        else:
            icon12.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.prev_btn.setIcon(icon12)

        self.control_buttons_layout.addWidget(self.prev_btn)

        self.move_backwards = QPushButton(self.frame)
        self.control_buttons_group.addButton(self.move_backwards)
        self.move_backwards.setObjectName(u"move_backwards")
        icon13 = QIcon()
        iconThemeName = u"media-seek-backward"
        if QIcon.hasThemeIcon(iconThemeName):
            icon13 = QIcon.fromTheme(iconThemeName)
        else:
            icon13.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.move_backwards.setIcon(icon13)

        self.control_buttons_layout.addWidget(self.move_backwards)

        self.play_pause_btn = QPushButton(self.frame)
        self.control_buttons_group.addButton(self.play_pause_btn)
        self.play_pause_btn.setObjectName(u"play_pause_btn")
        icon14 = QIcon()
        iconThemeName = u"media-playback-start"
        if QIcon.hasThemeIcon(iconThemeName):
            icon14 = QIcon.fromTheme(iconThemeName)
        else:
            icon14.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.play_pause_btn.setIcon(icon14)

        self.control_buttons_layout.addWidget(self.play_pause_btn)

        self.move_towards = QPushButton(self.frame)
        self.control_buttons_group.addButton(self.move_towards)
        self.move_towards.setObjectName(u"move_towards")
        icon15 = QIcon()
        iconThemeName = u"media-seek-forward"
        if QIcon.hasThemeIcon(iconThemeName):
            icon15 = QIcon.fromTheme(iconThemeName)
        else:
            icon15.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.move_towards.setIcon(icon15)

        self.control_buttons_layout.addWidget(self.move_towards)

        self.next_btn = QPushButton(self.frame)
        self.control_buttons_group.addButton(self.next_btn)
        self.next_btn.setObjectName(u"next_btn")
        icon16 = QIcon()
        iconThemeName = u"media-skip-forward"
        if QIcon.hasThemeIcon(iconThemeName):
            icon16 = QIcon.fromTheme(iconThemeName)
        else:
            icon16.addFile(u".", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        self.next_btn.setIcon(icon16)

        self.control_buttons_layout.addWidget(self.next_btn)


        self.verticalLayout_6.addLayout(self.control_buttons_layout)


        self.horizontalLayout.addWidget(self.frame)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 655, 22))
        self.fileMenu = QMenu(self.menubar)
        self.fileMenu.setObjectName(u"fileMenu")
        self.playlistMenu = QMenu(self.menubar)
        self.playlistMenu.setObjectName(u"playlistMenu")
        self.programMenu = QMenu(self.menubar)
        self.programMenu.setObjectName(u"programMenu")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.fileMenu.menuAction())
        self.menubar.addAction(self.playlistMenu.menuAction())
        self.menubar.addAction(self.programMenu.menuAction())
        self.fileMenu.addAction(self.openFileAction)
        self.fileMenu.addAction(self.openFolderAction)
        self.fileMenu.addAction(self.newPlaylistAction)
        self.fileMenu.addAction(self.savePlaylistAction)
        self.fileMenu.addAction(self.openPlaylistAction)
        self.playlistMenu.addAction(self.addFileToPlaylist)
        self.playlistMenu.addAction(self.addFolderToPlaylist)
        self.playlistMenu.addAction(self.openFolderAsPlaylist)
        self.programMenu.addAction(self.manualAction)
        self.programMenu.addAction(self.licenseAction)
        self.programMenu.addAction(self.developersAction)
        self.programMenu.addSeparator()
        self.programMenu.addAction(self.exitAction)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"FishMusicPlayer", None))
        self.openFileAction.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u0444\u0430\u0439\u043b", None))
#if QT_CONFIG(shortcut)
        self.openFileAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
#endif // QT_CONFIG(shortcut)
        self.openFolderAction.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u043f\u0430\u043f\u043a\u0443", None))
#if QT_CONFIG(shortcut)
        self.openFolderAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+O", None))
#endif // QT_CONFIG(shortcut)
        self.addFileToPlaylist.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0444\u0430\u0439\u043b \u0432 \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.addFileToPlaylist.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+A", None))
#endif // QT_CONFIG(shortcut)
        self.addFolderToPlaylist.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u0430\u043f\u043a\u0443 \u0432 \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.addFolderToPlaylist.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+A", None))
#endif // QT_CONFIG(shortcut)
        self.openFolderAsPlaylist.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u043f\u0430\u043f\u043a\u0443 \u043a\u0430\u043a \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.openFolderAsPlaylist.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Alt+A", None))
#endif // QT_CONFIG(shortcut)
        self.newPlaylistAction.setText(QCoreApplication.translate("MainWindow", u"\u041d\u043e\u0432\u044b\u0439 \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.newPlaylistAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.savePlaylistAction.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.savePlaylistAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
#endif // QT_CONFIG(shortcut)
        self.openPlaylistAction.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u043f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
#if QT_CONFIG(shortcut)
        self.openPlaylistAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
#endif // QT_CONFIG(shortcut)
        self.licenseAction.setText(QCoreApplication.translate("MainWindow", u"\u041b\u0438\u0446\u0435\u043d\u0437\u0438\u044f", None))
#if QT_CONFIG(shortcut)
        self.licenseAction.setShortcut(QCoreApplication.translate("MainWindow", u"F2", None))
#endif // QT_CONFIG(shortcut)
        self.developersAction.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0434\u0430\u0442\u0435\u043b\u0438", None))
#if QT_CONFIG(shortcut)
        self.developersAction.setShortcut(QCoreApplication.translate("MainWindow", u"F3", None))
#endif // QT_CONFIG(shortcut)
        self.manualAction.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
#if QT_CONFIG(shortcut)
        self.manualAction.setShortcut(QCoreApplication.translate("MainWindow", u"F1", None))
#endif // QT_CONFIG(shortcut)
        self.exitAction.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0445\u043e\u0434", None))
#if QT_CONFIG(shortcut)
        self.exitAction.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Q", None))
#endif // QT_CONFIG(shortcut)
        self.title.setText(QCoreApplication.translate("MainWindow", u"Fish Music Player", None))
        self.platlist_edit.setText(QCoreApplication.translate("MainWindow", u"\u041a\u0418\u041d\u041e", None))
        self.shuffle_btn.setText("")
        self.repeat_btn.setText("")
        self.cover.setText("")
        self.song_name.setText(QCoreApplication.translate("MainWindow", u"?", None))
        self.artist_name.setText(QCoreApplication.translate("MainWindow", u"? - ?", None))
        self.song_duration.setText(QCoreApplication.translate("MainWindow", u"00:00 - 00:00", None))
        self.prev_btn.setText("")
        self.move_backwards.setText("")
        self.play_pause_btn.setText("")
        self.move_towards.setText("")
        self.next_btn.setText("")
        self.fileMenu.setTitle(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0439\u043b", None))
        self.playlistMenu.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u043b\u0435\u0439\u043b\u0438\u0441\u0442", None))
        self.programMenu.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0430", None))
    # retranslateUi

