import os
from pdf2image import convert_from_path

def convert_pdfs_in_folder(input_folder, output_base="hasil_konversi"):
    # Pastikan folder output utama ada
    if not os.path.exists(output_base):
        os.makedirs(output_base)

    # Loop semua file di folder input
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(input_folder, filename)
            pdf_name = os.path.splitext(filename)[0]  # contoh: 1.pdf -> 1

            # Buat folder output untuk file ini
            output_folder = os.path.join(output_base, pdf_name)
            os.makedirs(output_folder, exist_ok=True)

            print(f"🚀 Mengonversi '{filename}'...")

            # Konversi PDF ke gambar
            images = convert_from_path(pdf_path, dpi=300)

            # Simpan setiap halaman jadi JPG
            for i, image in enumerate(images, start=1):
                output_path = os.path.join(output_folder, f"{i}.jpg")
                image.save(output_path, 'JPEG')
                print(f"  ➤ Halaman {i} disimpan: {output_path}")

            print(f"✅ '{filename}' selesai dikonversi ke {output_folder}\n")

    print("🎉 Semua file PDF selesai dikonversi!")

if __name__ == "__main__":
    # Folder tempat file PDF berada
    input_folder = "folder_pdf"  # ubah sesuai lokasi folder PDF kamu
    convert_pdfs_in_folder(input_folder)
