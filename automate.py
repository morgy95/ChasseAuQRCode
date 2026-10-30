import json
import os
from bs4 import BeautifulSoup
import qrcode
from spire.doc import *
from spire.doc.documents import *

# ==========================================
# Configuration
# ==========================================

BASE_URL = "https://gorgeous-puffpuff-51599b.netlify.app/GenerationPy"

json_file_path = "BDDE.json"
audio_json_path = "BDDA.json"

output_dir = "GenerationPy"
qr_dir = os.path.join(output_dir, "QRcode")

urls = []

os.makedirs(output_dir, exist_ok=True)
os.makedirs(qr_dir, exist_ok=True)

# ==========================================
# Génération des énigmes HTML
# ==========================================

with open(json_file_path, "r", encoding="utf-8") as f:
    enigmes = json.load(f)

with open("enigmeE0.html", "r", encoding="utf-8") as f:
    template = BeautifulSoup(f, "lxml")

print("Document modèle chargé.")

for i, enigme in enumerate(enigmes, start=1):

    soup = BeautifulSoup(str(template), "lxml")

    for text_node in soup.find_all(string=True):

        texte = str(text_node)

        texte = texte.replace("%enigme%", enigme.get("enigme", ""))
        texte = texte.replace("%reponse1%", enigme.get("reponse1", ""))
        texte = texte.replace("%reponse2%", enigme.get("reponse2", ""))

        text_node.replace_with(texte)

    filename = f"enigmeE{i}.html"

    output_file = os.path.join(output_dir, filename)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(soup))

    url = f"{BASE_URL}/{filename}"
    urls.append(url)

    print(f"[{i}/{len(enigmes)}] {filename} créé.")

# ==========================================
# Génération du fichier audio
# ==========================================

with open(audio_json_path, "r", encoding="utf-8") as f:
    audios = json.load(f)

with open("enigmeA0.html", "r", encoding="utf-8") as f:
    html_audio = f.read()

for i, audio in enumerate(audios, start=1):

    html_audio = html_audio.replace(
        f"%musique{i}%",
        audio.get("musique", "")
    )

    html_audio = html_audio.replace(
        f"%reponse{i}%",
        audio.get("reponse", "")
    )

audio_filename = "enigmeA1.html"

audio_output = os.path.join(output_dir, audio_filename)

with open(audio_output, "w", encoding="utf-8") as f:
    f.write(html_audio)

urls.append(f"{BASE_URL}/{audio_filename}")

print("Fichier audio généré.")

# ==========================================
# Génération des QR Codes
# ==========================================

print("Génération des QR Codes...")

for i, url in enumerate(urls, start=1):

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    qr_path = os.path.join(
        qr_dir,
        f"QR_code_{i}.png"
    )

    img.save(qr_path)

    print(f"QR Code {i} créé.")

# ==========================================
# Génération du document Word
# ==========================================

print("Génération du document Word...")

doc = Document()

section = doc.AddSection()

for i, url in enumerate(urls, start=1):

    paragraph = section.AddParagraph()

    paragraph.AppendText(f"Énigme {i}\n")
    paragraph.AppendText(url + "\n\n")

    qr_path = os.path.join(
        qr_dir,
        f"QR_code_{i}.png"
    )

    if os.path.exists(qr_path):
        paragraph.AppendPicture(qr_path)
    else:
        paragraph.AppendText("QR Code introuvable.")

    paragraph.AppendText("\n\n")

final_doc = os.path.join(
    output_dir,
    "QRcode_final.docx"
)

doc.SaveToFile(
    final_doc,
    FileFormat.Docx
)

doc.Close()

print("\n======================================")
print("Génération terminée avec succès !")
print(f"{len(enigmes)} énigmes créées")
print("1 fichier audio créé")
print(f"{len(urls)} QR Codes générés")
print(f"Document Word : {final_doc}")
print("======================================")