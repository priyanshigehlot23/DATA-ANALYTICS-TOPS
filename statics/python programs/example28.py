url="https://www.gmail.com"
if url.startwith("https://")or url.startwith("http://"):
    if url.endswith(".com")or url.endswith(".in"):
     print("valid url")

    else:
     print("invalid url")
else:
  print("invalid")


