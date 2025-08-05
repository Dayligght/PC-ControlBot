#!/usr/bin/env python3
"""
Простой HTTP сервер для демонстрации 3D кристалла
Запустите этот скрипт и откройте http://localhost:8000 в браузере
"""

import http.server
import socketserver
import os
import webbrowser
from threading import Timer

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Добавляем заголовки CORS для загрузки FBX файлов
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def open_browser():
    """Открыть браузер через 1 секунду после запуска сервера"""
    webbrowser.open(f'http://localhost:{PORT}')

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Запланировать открытие браузера
    Timer(1.0, open_browser).start()
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"🌐 Сервер запущен на http://localhost:{PORT}")
        print(f"📁 Рабочая директория: {os.getcwd()}")
        print(f"💎 Откройте http://localhost:{PORT} для просмотра 3D кристалла")
        print("📋 Поместите файл base.fbx в эту директорию")
        print("⏹️  Нажмите Ctrl+C для остановки сервера")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Сервер остановлен")