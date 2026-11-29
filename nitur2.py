import urllib.parse
import webbrowser

pic_name = input("enter your picture name: ")

url = f"https://www.google.com/search?q={pic_name}&tbm=isch"

webbrowser.open(url)
