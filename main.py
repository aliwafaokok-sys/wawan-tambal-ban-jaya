import webview

APP_URL = "https://script.google.com/macros/s/AKfycbxLgH-8UfLWCSco3n4aR2x2ENm3TO2gfO5qwVRDDlGpGGB8Nv8Fezflxgvx2zLOuI0/exec"
APP_TITLE = "wawan tambal ba jaya"

webview.create_window(APP_TITLE, APP_URL, width=1200, height=800)
webview.start()
