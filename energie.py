from docx import Document
from docx.shared import Pt

# Création du document Word
doc = Document()

# Ajouter un titre centré
title = doc.add_heading('Énergie Géothermique', level=1)
title.alignment = 1  # centrer le titre

# Fonction pour ajouter paragraphe avec taille 22
def add_paragraph(text):
    if text.strip() == "":
        # éviter les paragraphes vides
        return
    p = doc.add_paragraph(text)
    run = p.runs[0]
    run.font.size = Pt(22)

# Contenu
add_paragraph("Définition :")
add_paragraph("L’énergie géothermique est une énergie renouvelable qui utilise la chaleur provenant de l’intérieur de la Terre pour produire de l’électricité ou du chauffage.")

add_paragraph("Fonctionnement :")
add_paragraph("1. On fore en profondeur pour atteindre des zones chaudes sous la surface.")
add_paragraph("2. La chaleur de la Terre chauffe de l’eau ou de la vapeur.")
add_paragraph("3. Cette vapeur fait tourner une turbine qui produit de l’électricité.")
add_paragraph("4. La chaleur peut aussi être utilisée directement pour chauffer des bâtiments.")

add_paragraph("Lieux d’utilisation :")
add_paragraph("Zones volcaniques ou géologiquement actives (Islande, Italie).")
add_paragraph("Certaines villes utilisent la géothermie pour le chauffage urbain.")

add_paragraph("Avantages :")
add_paragraph("Énergie stable, disponible 24h/24.")
add_paragraph("Peu polluante.")
add_paragraph("Faible coût après installation.")

add_paragraph("Inconvénients :")
add_paragraph("Possible seulement dans certaines zones géographiques.")
add_paragraph("Coût d’installation élevé.")
add_paragraph("Risques géologiques minimes (micro-séismes).")

add_paragraph("Exemple :")
add_paragraph("L’Islande utilise beaucoup la géothermie pour chauffer ses maisons et produire de l’électricité.")

# Enregistrer le document
doc.save("Energie_Geothermique.docx")
