import json
import os
from bs4 import BeautifulSoup
import qrcode
from spire.doc import *
from spire.doc.documents import *

json_file_path = "BDDE.json"
output_dir = "GenerationPy"
qr_dir = os.path.join(output_dir, "QRcode")
urls = []

os.makedirs(output_dir, exist_ok=True)
os.makedirs(qr_dir, exist_ok=True)

with open(json_file_path, "r", encoding="utf-8") as f:
    enigmes = json.load(f)

with open("enigmeE0.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "lxml")

print("Document modèle chargé.")

for i, enigme in enumerate(enigmes, start=1):
    new_soup = BeautifulSoup(str(soup), "lxml")

    for text_node in new_soup.find_all(string=True):
        current_text = str(text_node)
        
        if any(p in current_text for p in ["%enigme%", "%reponse1%", "%reponse2%"]):
            new_text = current_text.replace("%enigme%", enigme.get("enigme", ""))
            new_text = new_text.replace("%reponse1%", enigme.get("reponse1", ""))
            new_text = new_text.replace("%reponse2%", enigme.get("reponse2", ""))
            text_node.replace_with(new_text)

    filename = f"enigmeE{i}.html"
    output_file = os.path.join(output_dir, filename)
    urls.append(filename)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(new_soup))

    print(f"[{i}/{len(enigmes)}] {output_file} créé avec succès.")


with open("BDDA.json", "r", encoding="utf-8") as f:
    audios = json.load(f)

with open("enigmeA0.html", "r", encoding="utf-8") as f:
    html_content = f.read()

for i, audio in enumerate(audios, start=1):
    html_content = html_content.replace(f"%musique{i}%", audio.get("musique", ""))
    html_content = html_content.replace(f"%reponse{i}%", audio.get("reponse", ""))

audio_output_file = os.path.join(output_dir, "enigmeA1.html")
with open(audio_output_file, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Fichier audio final généré : {audio_output_file}")


print("Génération des QR codes...")

for i, url in enumerate(urls, start=1):
    qr = qrcode.QRCode()
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img_path = os.path.join(qr_dir, f"QR_code_{i}.png")
    img.save(img_path)
    

print("Génération du document Word...")
doc = Document()
section = doc.AddSection()

for i in range(1, len(urls) + 1):
    paragraph = section.AddParagraph()
    paragraph.AppendText(f"Enigme {i}\n")
    
    # Récupération du bon chemin de l'image
    qr_path = os.path.join(qr_dir, f"QR_code_{i}.png")
    if os.path.exists(qr_path):
        paragraph.AppendPicture(qr_path)
    else:
        print(f"Attention : L'image {qr_path} est introuvable.")

final_doc = os.path.join(output_dir, "QRcode_final.docx")
doc.SaveToFile(final_doc, FileFormat.Docx)
doc.Close()

print(f"Document final généré avec succès : {final_doc}")