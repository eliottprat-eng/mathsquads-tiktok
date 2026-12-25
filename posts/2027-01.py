# Posts TikTok MathSquads — janvier 2027.
# Les 10 premiers jours ouvrés de janvier (4-8 et 11-15) reprennent des vidéos de décembre (voir CALENDRIER.md).
# Ce fichier ne contient que les 10 nouvelles vidéos : 18-22 et 25-29 janvier.
# "say" = texte lu par la voix off (tout en mots), "sub" = sous-titre affiché.
# "checks" = expressions Python/sympy qui doivent être vraies (vérifiées avant rendu).

CORAL, SAGE, INK = "#E1613E", "#4F7A5E", "#1B2A44"
def pill(t, bg=CORAL): return {"k": "pill", "t": t, "bg": bg}
def h(t, s=90, after=40): return {"k": "h", "t": t, "s": s, "after": after}
def big(t, s=300, after=40): return {"k": "big", "t": t, "s": s, "after": after}
def card(t, s=96, c=INK, o=None, after=50): return {"k": "card", "t": t, "s": s, "c": c, "o": o, "after": after}
def good(t, s=96): return card(t, s, c=SAGE, o=SAGE)
def bad(t, s=96): return card(t, s, c=CORAL, o=CORAL)
def p(t, s=50): return {"k": "p", "t": t, "s": s}
TAGS = "#maths #mathstok #brevet #bac #college #lycee #astucemaths #revisions"
TAGS_SUP = "#maths #mathstok #prepa #bac #terminale #astucemaths #etudiant"
CD = {"countdown": 3}

POSTS = [
 # 1 — défi division de fractions
 {"date": "2027-01-18", "name": "division-fractions", "title": "3/4 ÷ 1/2 = ?", "cta": "A",
  "checks": ["R(3,4) / R(1,2) == R(3,2)", "R(3,4) * R(1,2) == R(3,8)"],
  "caption": "3/4 ÷ 1/2 = 3/8 ? 🤔 Le réflexe à avoir pour le brevet blanc " + TAGS,
  "scenes": [
   {"slide": [pill("DÉFI MATHS · 4e-3e"), h("Combien fait…", 100, 20), big("3/4 ÷ 1/2", 200)], "top": 540,
    "say": "Combien fait trois quarts divisé par un demi ? Beaucoup répondent trois huitièmes.",
    "sub": "Combien fait 3/4 ÷ 1/2 ? Beaucoup répondent 3/8."},
   {"slide": "same", "say": "Et toi ? Trois secondes.", "sub": "Et toi ? 3 secondes."}, CD,
   {"slide": [pill("LA RÈGLE"), h("Diviser par une fraction, c'est multiplier par son INVERSE", 74, 50), card("÷ 1/2  →  × 2/1", 96)],
    "say": "La règle : diviser par une fraction, c'est multiplier par son inverse. Diviser par un demi, c'est multiplier par deux.",
    "sub": "La règle : diviser par une fraction, c'est multiplier par son inverse. ÷ 1/2, c'est × 2."},
   {"slide": [pill("RÉPONSE", SAGE), card("3/4 × 2 = 6/4", 96), good("= 3/2", 130)],
    "say": "Donc trois quarts fois deux, six quarts, c'est-à-dire trois demis. La réponse, c'est trois demis, pas trois huitièmes.",
    "sub": "Donc 3/4 × 2 = 6/4 = 3/2. La réponse : 3/2, pas 3/8."}]},

 # 2 — erreur distributivité
 {"date": "2027-01-19", "name": "distributivite-oubli", "title": "2(x + 5) = 2x + 5 ? Non !", "cta": "B",
  "checks": ["sp.expand(2*(x+5)) == 2*x+10", "2*(3+5) == 16", "2*3+5 == 11"],
  "caption": "2(x + 5) = 2x + 5 ? L'oubli qui coûte des points à chaque contrôle 😬 " + TAGS,
  "scenes": [
   {"slide": [pill("ERREUR CLASSIQUE · 5e-4e"), h("Tu écris encore ça ?", 96, 60), bad("2(x + 5) = 2x + 5", 96)], "top": 520,
    "say": "Si tu écris que deux fois, parenthèse, x plus cinq, égale deux x plus cinq, tu perds des points à chaque contrôle.",
    "sub": "Si tu écris 2(x + 5) = 2x + 5, tu perds des points à chaque contrôle."},
   {"slide": [pill("TESTE AVEC x = 3"), card("2 × (3 + 5) = 16", 84), bad("2 × 3 + 5 = 11", 84)],
    "say": "Teste avec x égale trois : deux fois huit, seize. Mais deux fois trois plus cinq, onze. Ça ne colle pas.",
    "sub": "Teste avec x = 3 : 2 × (3 + 5) = 16. Mais 2 × 3 + 5 = 11. Ça ne colle pas."},
   {"slide": [pill("LA RÈGLE", SAGE), h("Le 2 multiplie CHAQUE terme de la parenthèse", 76, 50), good("2(x + 5) = 2x + 10", 96)],
    "say": "La règle : le deux multiplie chaque terme de la parenthèse. Deux fois x, et deux fois cinq. Donc deux x plus dix.",
    "sub": "La règle : le 2 multiplie CHAQUE terme. 2 × x et 2 × 5. Donc 2x + 10."}]},

 # 3 — méthode équation produit nul
 {"date": "2027-01-20", "name": "produit-nul", "title": "(x − 2)(x + 3) = 0 en 10 s", "cta": "C",
  "checks": ["set(sp.solve((x-2)*(x+3), x)) == {2, -3}"],
  "caption": "Résoudre (x − 2)(x + 3) = 0 sans rien développer ⚡ Enregistre pour le bac blanc ! " + TAGS,
  "scenes": [
   {"slide": [pill("MÉTHODE · 3e-2nde"), h("Résoudre sans développer", 90, 20), big("(x − 2)(x + 3) = 0", 110)], "top": 560,
    "say": "Résoudre x moins deux, fois x plus trois, égale zéro. Surtout, ne développe pas !",
    "sub": "Résoudre (x − 2)(x + 3) = 0. Surtout, ne développe pas !"},
   {"slide": [pill("LA RÈGLE"), h("Un produit est nul si l'un des facteurs est nul", 80, 50), card("A × B = 0  ⇔  A = 0 ou B = 0", 64)],
    "say": "La règle : un produit est nul si, et seulement si, l'un de ses facteurs est nul.",
    "sub": "La règle : un produit est nul si et seulement si l'un des facteurs est nul."},
   {"slide": [pill("ON SÉPARE"), card("x − 2 = 0  →  x = 2", 80), card("x + 3 = 0  →  x = −3", 80)],
    "say": "Donc soit x moins deux égale zéro, et x égale deux. Soit x plus trois égale zéro, et x égale moins trois.",
    "sub": "Soit x − 2 = 0, donc x = 2. Soit x + 3 = 0, donc x = −3."},
   {"slide": [pill("RÉPONSE", SAGE), good("S = { −3 ; 2 }", 110), p("Deux solutions, sans aucun calcul compliqué.")],
    "say": "Deux solutions : moins trois et deux. Sans aucun calcul compliqué.",
    "sub": "Deux solutions : −3 et 2. Sans aucun calcul compliqué."}]},

 # 4 — défi somme infinie 1 + 1/2 + 1/4 + ...
 {"date": "2027-01-21", "name": "somme-moities-infinie", "title": "1 + 1/2 + 1/4 + … = ?", "cta": "A",
  "checks": ["sp.summation(R(1,2)**n, (n, 0, sp.oo)) == 2", "1 + R(1,2) + R(1,4) + R(1,8) == 2 - R(1,8)"],
  "caption": "On additionne une infinité de nombres… et on trouve 2 ?! 🤯 " + TAGS,
  "scenes": [
   {"slide": [pill("DÉFI · 1re-Terminale"), big("1 + 1/2 + 1/4 + 1/8 + …", 96), h("à l'infini, ça fait combien ?", 80)], "top": 560,
    "say": "Un, plus un demi, plus un quart, plus un huitième, et ainsi de suite à l'infini. Ça fait combien ?",
    "sub": "1 + 1/2 + 1/4 + 1/8 + … à l'infini. Ça fait combien ?"},
   {"slide": "same", "say": "L'infini ? Pas si vite.", "sub": "L'infini ? Pas si vite."}, CD,
   {"slide": [pill("IMAGINE"), h("Tu dois marcher 2 mètres", 86, 40), card("1 m, puis la moitié\nde ce qui reste", 76), p("Il reste 1 m, puis 1/2 m, puis 1/4 m…")],
    "say": "Imagine : tu dois marcher deux mètres. Tu fais un mètre, puis à chaque pas, la moitié de ce qui reste. Tu te rapproches toujours du bout, sans jamais le dépasser.",
    "sub": "Tu dois marcher 2 m. Tu fais 1 m, puis à chaque pas la moitié de ce qui reste. Tu t'approches du bout sans le dépasser."},
   {"slide": [pill("RÉPONSE", SAGE), good("= 2", 150), p("Une somme infinie peut avoir une valeur finie.")],
    "say": "Donc la somme vaut exactement deux. Une infinité de nombres, mais un résultat fini. C'est une série géométrique.",
    "sub": "La somme vaut exactement 2. Une infinité de nombres, un résultat fini : c'est une série géométrique."}]},

 # 5 — vrai ou faux ln(a + b)
 {"date": "2027-01-22", "name": "ln-somme", "title": "ln(a + b) = ln a + ln b ?", "cta": "B",
  "checks": ["sp.log(1) + sp.log(1) == 0", "sp.log(2) > 0", "abs(sp.log(2).evalf() - 0.69) < 0.01",
             "sp.expand_log(sp.log(a*b), force=True) == sp.log(a) + sp.log(b)"],
  "caption": "ln(a + b) = ln a + ln b ? 🚫 La faute qui fait bondir les correcteurs " + TAGS_SUP,
  "scenes": [
   {"slide": [pill("VRAI OU FAUX · Terminale-Prépa"), big("ln(a + b) = ln a + ln b", 84), p("pour tous a et b strictement positifs ?")], "top": 560,
    "say": "Vrai ou faux : logarithme de a plus b, égale logarithme de a plus logarithme de b ?",
    "sub": "Vrai ou faux : ln(a + b) = ln a + ln b ?"},
   {"slide": "same", "say": "Trois secondes.", "sub": "3 secondes."}, CD,
   {"slide": [pill("FAUX !"), h("Teste avec a = b = 1", 86, 40), card("ln(1 + 1) = ln 2 ≈ 0,69", 76), bad("ln 1 + ln 1 = 0", 84)],
    "say": "Faux ! Teste avec a et b égaux à un. Logarithme de deux, environ zéro virgule six neuf. Mais logarithme de un plus logarithme de un, ça fait zéro.",
    "sub": "Faux ! Avec a = b = 1 : ln 2 ≈ 0,69. Mais ln 1 + ln 1 = 0."},
   {"slide": [pill("LA BONNE FORMULE", SAGE), good("ln(a × b) = ln a + ln b", 80), p("Le ln transforme un PRODUIT en somme, pas une somme.")],
    "say": "La bonne formule : logarithme de a fois b, égale logarithme de a plus logarithme de b. Le logarithme transforme un produit en somme.",
    "sub": "La bonne formule : ln(a × b) = ln a + ln b. Le ln transforme un PRODUIT en somme."}]},

 # 6 — défi suite arithmétique
 {"date": "2027-01-25", "name": "suite-arithmetique-100e", "title": "3, 7, 11, 15… le 100e ?", "cta": "C",
  "checks": ["[3 + 4*k for k in range(4)] == [3, 7, 11, 15]", "3 + 99*4 == 399", "3 + 100*4 == 403"],
  "caption": "3, 7, 11, 15… quel est le 100e nombre ? 🔢 Sans tout écrire ! " + TAGS,
  "scenes": [
   {"slide": [pill("DÉFI · 1re"), big("3, 7, 11, 15, …", 130), h("Le 100e nombre ?", 90)], "top": 540,
    "say": "Trois, sept, onze, quinze, et ainsi de suite. Quel est le centième nombre ? Sans tout écrire !",
    "sub": "3, 7, 11, 15… Quel est le 100e nombre ? Sans tout écrire !"},
   {"slide": "same", "say": "Trois secondes.", "sub": "3 secondes."}, CD,
   {"slide": [pill("LA FORMULE"), h("On ajoute 4 à chaque fois", 86, 40), card("uₙ = u₁ + (n − 1) × r", 74), p("Suite arithmétique : u₁ = 3 et r = 4.")],
    "say": "On ajoute quatre à chaque fois : c'est une suite arithmétique de raison quatre. Le terme numéro n, c'est le premier terme, plus n moins un fois la raison.",
    "sub": "On ajoute 4 à chaque fois : suite arithmétique de raison 4. uₙ = u₁ + (n − 1) × r."},
   {"slide": [pill("RÉPONSE", SAGE), card("3 + 99 × 4", 96), good("= 399", 130), bad("et pas 403", 70)],
    "say": "Donc trois, plus quatre-vingt-dix-neuf fois quatre : trois cent quatre-vingt-dix-neuf. Pas quatre cent trois : entre le premier et le centième, il n'y a que quatre-vingt-dix-neuf sauts.",
    "sub": "Donc 3 + 99 × 4 = 399. Pas 403 : entre le 1er et le 100e, il n'y a que 99 sauts."}]},

 # 7 — erreur aire / périmètre du disque
 {"date": "2027-01-26", "name": "aire-perimetre-cercle", "title": "Aire du disque : πr² ou 2πr ?", "cta": "A",
  "checks": ["sp.pi*3**2 == 9*sp.pi", "2*sp.pi*3 == 6*sp.pi", "abs((9*sp.pi).evalf() - 28.3) < 0.05"],
  "caption": "Aire d'un disque : πr² ou 2πr ? 🍕 Ne les confonds plus jamais " + TAGS,
  "scenes": [
   {"slide": [pill("ERREUR CLASSIQUE · 6e-3e"), h("Aire d'un disque de rayon 3 cm", 84, 50), bad("A = 2 × π × 3 = 6π", 84)], "top": 520,
    "say": "Aire d'un disque de rayon trois centimètres : deux fois pi fois trois ? Non ! Ça, c'est le périmètre.",
    "sub": "Aire d'un disque de rayon 3 cm : 2 × π × 3 ? Non ! Ça, c'est le périmètre."},
   {"slide": [pill("LES DEUX FORMULES"), card("Périmètre = 2πr", 84), card("Aire = πr²", 84)],
    "say": "Les deux formules : le périmètre, c'est deux pi r. L'aire, c'est pi r carré.",
    "sub": "Les deux formules : périmètre = 2πr. Aire = πr²."},
   {"slide": [pill("L'ASTUCE"), h("Une aire est en cm²", 90, 40), card("donc il faut un « au carré » : r²", 68)],
    "say": "L'astuce pour ne plus jamais les confondre : une aire se mesure en centimètres carrés. Donc sa formule contient un carré.",
    "sub": "L'astuce : une aire se mesure en cm². Donc sa formule contient un carré : r²."},
   {"slide": [pill("RÉPONSE", SAGE), good("A = π × 3² = 9π", 90), p("soit environ 28,3 cm²")],
    "say": "Donc l'aire, c'est pi fois trois au carré : neuf pi, environ vingt-huit virgule trois centimètres carrés.",
    "sub": "Donc A = π × 3² = 9π ≈ 28,3 cm²."}]},

 # 8 — méthode équation de droite par 2 points
 {"date": "2027-01-27", "name": "equation-droite-2-points", "title": "L'équation d'une droite en 2 étapes", "cta": "B",
  "checks": ["R(7-3, 3-1) == 2", "3 - 2*1 == 1", "2*3 + 1 == 7"],
  "caption": "L'équation d'une droite qui passe par 2 points, en 2 étapes 📈 Enregistre pour le bac blanc ! " + TAGS,
  "scenes": [
   {"slide": [pill("MÉTHODE · 2nde"), h("La droite qui passe par", 86, 30), card("A(1 ; 3)   B(3 ; 7)", 84), h("Son équation ?", 86)], "top": 500,
    "say": "Trouver l'équation de la droite qui passe par A, un trois, et B, trois sept. En deux étapes.",
    "sub": "Trouver l'équation de la droite passant par A(1 ; 3) et B(3 ; 7). En 2 étapes."},
   {"slide": [pill("ÉTAPE 1 : LA PENTE"), card("m = (yB − yA) / (xB − xA)", 66), card("m = (7 − 3) / (3 − 1) = 2", 74)],
    "say": "Étape un : la pente. Différence des y, sur différence des x. Sept moins trois, sur trois moins un : quatre sur deux, donc deux.",
    "sub": "Étape 1 : la pente m = (yB − yA)/(xB − xA) = (7 − 3)/(3 − 1) = 2."},
   {"slide": [pill("ÉTAPE 2 : L'ORDONNÉE À L'ORIGINE"), card("y = 2x + p", 90), card("3 = 2 × 1 + p  →  p = 1", 70)],
    "say": "Étape deux : y égale deux x plus p. On remplace par le point A : trois égale deux fois un plus p. Donc p égale un.",
    "sub": "Étape 2 : y = 2x + p. Avec A : 3 = 2 × 1 + p, donc p = 1."},
   {"slide": [pill("RÉPONSE", SAGE), good("y = 2x + 1", 120), p("Vérif avec B : 2 × 3 + 1 = 7")],
    "say": "L'équation, c'est y égale deux x plus un. Et on vérifie avec B : deux fois trois plus un, ça fait bien sept.",
    "sub": "L'équation : y = 2x + 1. Vérif avec B : 2 × 3 + 1 = 7"}]},

 # 9 — défi combinaisons (délégués)
 {"date": "2027-01-28", "name": "combinaisons-delegues", "title": "2 délégués parmi 30 : combien de choix ?", "cta": "C",
  "checks": ["sp.binomial(30, 2) == 435", "30*29 == 870", "R(870, 2) == 435"],
  "caption": "30 élèves, 2 délégués : combien de duos possibles ? 🗳️ Le piège du dénombrement " + TAGS_SUP,
  "scenes": [
   {"slide": [pill("DÉFI · Terminale"), h("Une classe de 30 élèves", 86, 30), h("On choisit 2 délégués.", 86, 40), h("Combien de duos possibles ?", 80)], "top": 520,
    "say": "Dans une classe de trente élèves, on choisit deux délégués. Combien de duos différents sont possibles ?",
    "sub": "Classe de 30 élèves, on choisit 2 délégués. Combien de duos possibles ?"},
   {"slide": "same", "say": "Trois secondes.", "sub": "3 secondes."}, CD,
   {"slide": [pill("LE PIÈGE"), bad("30 × 29 = 870", 96), p("Le duo Léa-Tom est compté deux fois : Léa-Tom et Tom-Léa.")],
    "say": "Le piège : trente choix pour le premier, vingt-neuf pour le second, huit cent soixante-dix. Mais chaque duo est compté deux fois : Léa et Tom, puis Tom et Léa.",
    "sub": "Le piège : 30 × 29 = 870. Mais chaque duo est compté deux fois : Léa-Tom et Tom-Léa."},
   {"slide": [pill("RÉPONSE", SAGE), card("870 ÷ 2", 96), good("= 435 duos", 110), p("C'est le coefficient binomial « 2 parmi 30 ».")],
    "say": "Donc on divise par deux : quatre cent trente-cinq duos. C'est le coefficient binomial, deux parmi trente.",
    "sub": "Donc 870 ÷ 2 = 435 duos. C'est le coefficient binomial « 2 parmi 30 »."}]},

 # 10 — défi logique escargot
 {"date": "2027-01-29", "name": "escargot-puits", "title": "L'escargot dans le puits", "cta": "A",
  "checks": ["min(d for d in range(1, 20) if (d - 1)*(3 - 2) + 3 >= 10) == 8"],
  "caption": "L'escargot dans le puits : 10 jours ? Presque tout le monde se trompe 🐌 " + TAGS,
  "scenes": [
   {"slide": [pill("DÉFI LOGIQUE · Collège"), h("Un escargot au fond d'un puits de 10 m", 80, 40), card("le jour : +3 m\nla nuit : −2 m", 84), h("Il sort quand ?", 86)], "top": 460,
    "say": "Un escargot est au fond d'un puits de dix mètres. Le jour, il monte de trois mètres. La nuit, il glisse de deux mètres. En combien de jours sort-il ?",
    "sub": "Un escargot au fond d'un puits de 10 m. Le jour +3 m, la nuit −2 m. En combien de jours sort-il ?"},
   {"slide": "same", "say": "Dix jours ? Pas si vite.", "sub": "10 jours ? Pas si vite."}, CD,
   {"slide": [pill("LE RAISONNEMENT"), card("+1 m par jour et nuit", 80), card("après 7 nuits : 7 m", 80)],
    "say": "Sur un jour et une nuit, il gagne un mètre. Donc après sept jours et sept nuits, il est à sept mètres.",
    "sub": "Sur un jour et une nuit, il gagne 1 m. Après 7 jours et 7 nuits, il est à 7 m."},
   {"slide": [pill("RÉPONSE", SAGE), card("8e jour : 7 + 3 = 10 m", 80), good("8 jours !", 130)],
    "say": "Le huitième jour, il monte de trois mètres : sept plus trois, dix. Il est sorti, il n'a plus besoin de glisser. Réponse : huit jours, pas dix.",
    "sub": "Le 8e jour : 7 + 3 = 10 m. Il est sorti avant la nuit. Réponse : 8 jours, pas 10."}]},
]
