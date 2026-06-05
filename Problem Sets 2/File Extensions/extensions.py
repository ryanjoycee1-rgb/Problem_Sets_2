file = input("filename : ").strip().lower()

if file.endswith(".gif"):
    print("image/gif")
if file.endswith(".jpg"):
    print("image/jpg")
if file.endswith(".jpeg"):
    print("image/jpeg")
if file.endswith(".png"):
    print("image/png")
if file.endswith("pdf"):
    print("application/pdf")
if  file.endswith("txt"):
    print("application/text")
if file.endswith("zip"):
    print("application/zip")

else:
    print("application/octet-stream")






