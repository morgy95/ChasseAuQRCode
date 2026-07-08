from bs4 import BeautifulSoup
import json
import os

json_file_path = "BDDE.json"
output_dir = "GenerationPy"

os.makedirs(output_dir, exist_ok=True)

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

    output_file = os.path.join(output_dir, f"enigmeE{i}.html")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(str(new_soup))

    print(f"[{i}/{len(enigmes)}] {output_file} créé avec succès.")


with open("BDDA.json", encoding="utf-8") as f:
    audios = json.load(f)

with open("enigmeA0.html", encoding="utf-8") as f:
    html = f.read()

for i, audio in enumerate(audios, start=1):
    html = html.replace(f"%musique{i}%", audio["musique"])
    html = html.replace(f"%reponse{i}%", audio["reponse"])

with open(os.path.join(output_dir, "enigmeA1.html"), "w", encoding="utf-8") as f:
    f.write(html)