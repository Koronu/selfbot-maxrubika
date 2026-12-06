from maxrubika import Messenger
import base64

transparent_png = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
)

with Messenger("rubika.maxrubika") as app:
    app.upload_avatar("me", main_image=transparent_png)
