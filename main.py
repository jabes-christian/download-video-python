from pytubefix import YouTube
from pytubefix.cli import on_progress

# url = "https://youtu.be/h0ExiCuBif8"
url = "https://www.youtube.com/watch?v=ySfpFR6dEKQ"

destino = "pasta_downloads"

yt = YouTube(url, on_progress_callback=on_progress)
print(yt.title)

ys = yt.streams.get_highest_resolution()

ys.download(output_path=destino)
