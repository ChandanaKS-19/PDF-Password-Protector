from PyPDF2 import PdfReader,PdfWriter

filename = input("Enter the name of the PDF to protect(e.g.myfile.pdf):").strip()

try:
    reader = PdfReader(filename)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

        writer.encrypt("yourpassword")
        with open("protected_" +  filename,"wb")as f:
            writer.write(f)

            print("PDF successfully protected and saved as protected_" + filename)

except FileNotFoundError:
                print(f"Error:file '{filename} not found.Please check the name and try again.")