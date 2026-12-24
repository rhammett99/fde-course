file_type = input("Enter file name: ")

match file_type:
    case _ if file_type.endswith("gif"):
        print("image/gif")
    case _ if file_type.endswith("jpg"):
        print("image/jpeg")
    case _ if file_type.endswith("jpeg"):
        print("image/jpeg")
    case _ if file_type.endswith("png"):
        print("image/png")
    case _ if file_type.endswith("pdf"):
        print("application/pdf")
    case _ if file_type.endswith("txt"):
        print("text/plain")
    case _ if file_type.endswith("zip"):
        print("application/zip")
    case _:
        print("application/octet-stream")