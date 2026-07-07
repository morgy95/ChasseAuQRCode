# 🧭 Chasse au QR Code – Générateur d'Énigmes pour Animation (BAFA)

Ce projet est un script d'automatisation Python spécialement conçu pour organiser **un grands jeux et chasses aux QR codes** en accueil de loisirs ou en colonie de vacances. 

Il permet à un animateur de générer instantanément un ensemble de pages HTML personnalisées (contenant des énigmes écrites et des indices audio) à partir d'un modèle unique et d'une base de données centralisée.

## 🏃‍♂️ Comment ça marche sur le terrain ?
1. L'animateur cache des QR codes plastifiés dans la zone de jeu.
2. Les jeunes (ou l'animateur-relais) scannent les QR codes avec leur téléphone.
3. Ils sont redirigés vers les pages HTML générées par ce script, où ils découvrent leur **énigme écrite** et/ou un **indice audio** à écouter pour continuer l'aventure.

## 🚀 Fonctionnalités du Script

* **Génération de masse :** Crée un fichier HTML unique pour chaque énigme en un seul clic.
* **Remplissage dynamique :** Remplace les balises de texte `%enigme%`, `%reponse1%`, `%reponse2%` présentes dans le modèle HTML par les vraies données du jeu.
* **Support Audio & Écrit :** Permet d'intégrer facilement du texte et des lecteurs audio pour l'immersion des enfants.
* **Dossier automatisé :** Crée et range proprement les pages générées dans un dossier `GenerationPy/`.

## 📁 Structure du Projet

```text
chasseAuQR/
├── GenerationPy/          # Les pages HTML finales à héberger/ouvrir (générées automatiquement)
├── BDDE.json              # Ta liste d'énigmes et de réponses au format JSON
├── enigmeE0.html          # Ton modèle HTML de base avec le design et les %placeholders%
├── automate.py            # Le script de génération automatique
└── README.md              # La documentation que tu lis actuellement
