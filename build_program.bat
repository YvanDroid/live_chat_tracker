cd /d %~dp0
pyinstaller --noconfirm .\yt_chat_downloader.spec
7z a -tzip .\yt_chat_downloader.zip .\dist\yt_chat_downloader\* 