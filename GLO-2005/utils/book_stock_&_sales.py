"""
Description :
-----------
Ce script aide à peupler les tables "inventaires" et "ventes" de notre base de données.
Il effectue les opérations suivantes :
 - Lit une chaîne de caractères multi-lignes contenant des données de livres.
 - Pour chaque ligne non vide, il extrait l'ISBN et génère aléatoirement un stock/ventes.
 - Affiche l'ISBN et le stock/ventes correspondant.

Fonctions principales :
   - Traitement ligne par ligne des données pour extraire l'ISBN.
   - Génération d'une quantité de stock/ventes aléatoire.

"""

import random

data = """100000001, The Catcher in the Rye, Herman Melville, Pocket, 168.63, 1998, Fantastique, https://placehold.co/200x300/BA9E4A/000000?text=The+Catcher+in+the+Rye%0AHerman+Melville&font=arial
100000002, The Hobbit, Charlotte Brontë, Gallimard, 84.00, 1992, Horreur, https://placehold.co/200x300/6AC356/000000?text=The+Hobbit%0ACharlotte+Bront%C3%AB&font=times-new-roman
100000003, The Brothers Karamazov, Oscar Wilde, Pocket, 6.42, 1984, Poetry, https://placehold.co/200x300/71376C/000000?text=The+Brothers+Karamazov%0AOscar+Wilde&font=fantasy
100000004, Harry Potter and the Philosopher's Stone, Guy de Maupassant, Hachette, 64.32, 1990, Sci-Fi, https://placehold.co/200x300/F120C4/000000?text=Harry+Potter+and+the+Philosopher%27s+Stone%0AGuy+de+Maupassant&font=cursive
100000005, Germinal, Gabriel García Márquez, Actes Sud, 78.94, 1966, Horreur, https://placehold.co/200x300/BBE3B4/000000?text=Germinal%0AGabriel+Garc%C3%ADa+M%C3%A1rquez&font=serif
100000006, The Count of Monte Cristo, Stephen King, Gallimard, 10.22, 1976, Policier, https://placehold.co/200x300/4C9DB7/000000?text=The+Count+of+Monte+Cristo%0AStephen+King&font=georgia
100000007, Brave New World, J.K. Rowling, Folio, 89.84, 1977, Fantastique, https://placehold.co/200x300/DF4C07/000000?text=Brave+New+World%0AJ.K.+Rowling&font=monospace
100000008, The Odyssey, Jane Austen, Folio, 93.26, 1986, Essai, https://placehold.co/200x300/ECA77C/000000?text=The+Odyssey%0AJane+Austen&font=sans-serif
100000009, The Chronicles of Narnia, Émile Zola, Pocket, 9.45, 2017, Poetry, https://placehold.co/200x300/582489/000000?text=The+Chronicles+of+Narnia%0A%C3%89mile+Zola&font=arial
100000010, Les Misérables, Mary Shelley, Hachette, 27.79, 2002, Roman, https://placehold.co/200x300/2BF45A/000000?text=Les+Mis%C3%A9rables%0AMary+Shelley&font=times-new-roman
100000011, Les Fleurs du mal, Orson Scott Card, Gallimard, 22.72, 1960, Sci-Fi, https://placehold.co/200x300/D95308/000000?text=Les+Fleurs+du+mal%0AOrson+Scott+Card&font=cursive
100000012, Don Quixote, Ray Bradbury, Actes Sud, 8.90, 1978, Poetry, https://placehold.co/200x300/E8566B/000000?text=Don+Quixote%0ARay+Bradbury&font=serif
100000013, The Shining, Arthur Conan Doyle, Gallimard, 14.94, 1977, Horreur, https://placehold.co/200x300/2D9424/000000?text=The+Shining%0AArthur+Conan+Doyle&font=arial
100000014, L'Étranger, Mary Shelley, Pocket, 680.91, 1959, Fantastique, https://placehold.co/200x300/F1DE2C/000000?text=L%27%C3%89tranger%0AMary+Shelley&font=monospace
100000015, Sense and Sensibility, George Orwell, Folio, 52.95, 2009, Poetry, https://placehold.co/200x300/58DFDE/000000?text=Sense+and+Sensibility%0AGeorge+Orwell&font=fantasy
100000016, Foundation, Mark Twain, Flammarion, 38.04, 1965, Poetry, https://placehold.co/200x300/5C5FDD/000000?text=Foundation%0AMark+Twain&font=serif
100000017, War and Peace, Charlotte Brontë, Pocket, 13.85, 1980, Sci-Fi, https://placehold.co/200x300/2FAB24/000000?text=War+and+Peace%0ACharlotte+Bront%C3%AB&font=cursive
100000018, Crime and Punishment, C.S. Lewis, Gallimard, 35.48, 2025, Essai, https://placehold.co/200x300/BAF962/000000?text=Crime+and+Punishment%0AC.S.+Lewis&font=monospace
100000019, Les Trois Mousquetaires, J.D. Salinger, Folio, 66.34, 1990, Fantastique, https://placehold.co/200x300/695497/000000?text=Les+Trois+Mousquetaires%0AJ.D.+Salinger&font=georgia
100000020, 1984, Leo Tolstoy, Pocket, 24.97, 2017, Poetry, https://placehold.co/200x300/22C3E0/000000?text=1984%0ALeo+Tolstoy&font=sans-serif
100000021, Bel-Ami, Charlotte Brontë, Flammarion, 36.43, 2005, Fantastique, https://placehold.co/200x300/0DE63E/000000?text=Bel-Ami%0ACharlotte+Bront%C3%AB&font=arial
100000022, Pride and Prejudice, Albert Camus, Folio, 85.29, 1955, Romance, https://placehold.co/200x300/2E3D2A/000000?text=Pride+and+Prejudice%0AAlbert+Camus&font=times-new-roman
100000023, Ulysses, Émile Zola, Hachette, 99.27, 1962, Biography, https://placehold.co/200x300/08F7C5/000000?text=Ulysses%0A%C3%89mile+Zola&font=cursive
100000024, The Picture of Dorian Gray, J.K. Rowling, Folio, 30.58, 2016, Roman, https://placehold.co/200x300/B1523E/000000?text=The+Picture+of+Dorian+Gray%0AJ.K.+Rowling&font=serif
100000025, Frankenstein, Miguel de Cervantes, Flammarion, 59.87, 1975, Policier, https://placehold.co/200x300/3CB2F5/000000?text=Frankenstein%0AMiguel+de+Cervantes&font=monospace
100000026, Les Misérables, Harper Lee, Pocket, 1.96, 2023, Horreur, https://placehold.co/200x300/FE3565/000000?text=Les+Mis%C3%A9rables%0AHarper+Lee&font=georgia
100000027, The Shining, Charlotte Brontë, Gallimard, 88.71, 2009, Horreur, https://placehold.co/200x300/F06D16/000000?text=The+Shining%0ACharlotte+Bront%C3%AB&font=sans-serif
100000028, Bel-Ami, Franz Kafka, Actes Sud, 14.85, 1977, Essai, https://placehold.co/200x300/2B7675/000000?text=Bel-Ami%0AFranz+Kafka&font=arial
100000029, Fahrenheit 451, Oscar Wilde, Pocket, 93.03, 2021, Jeunesse, https://placehold.co/200x300/5CBB55/000000?text=Fahrenheit+451%0AOscar+Wilde&font=georgia
100000030, Dracula, Aldous Huxley, Folio, 1152.26, 1968, Fantastique, https://placehold.co/200x300/78D0B5/000000?text=Dracula%0AAldous+Huxley&font=times-new-roman
100000031, Sense and Sensibility, J.D. Salinger, Hachette, 98.40, 2015, Policier, https://placehold.co/200x300/29CF1B/000000?text=Sense+and+Sensibility%0AJ.D.+Salinger&font=fantasy
100000032, The Stranger, Jack London, Folio, 14.50, 2011, Horreur, https://placehold.co/200x300/1866B3/000000?text=The+Stranger%0AJack+London&font=cursive
100000033, Bel-Ami, Bram Stoker, Gallimard, 594.30, 1973, Roman, https://placehold.co/200x300/2D2A61/000000?text=Bel-Ami%0ABram+Stoker&font=monospace
100000034, One Hundred Years of Solitude, Gustave Flaubert, Actes Sud, 26.67, 1988, Biography, https://placehold.co/200x300/A790BD/000000?text=One+Hundred+Years+of+Solitude%0AGustave+Flaubert&font=serif
100000035, Dune, Harper Lee, Folio, 39.86, 2000, Poetry, https://placehold.co/200x300/4FEA3E/000000?text=Dune%0AHarper+Lee&font=arial
100000036, To Kill a Mockingbird, Mark Twain, Pocket, 88.01, 1983, Roman, https://placehold.co/200x300/966FD2/000000?text=To+Kill+a+Mockingbird%0AMark+Twain&font=georgia
100000037, The Picture of Dorian Gray, Jack London, Hachette, 35.08, 1964, Romance, https://placehold.co/200x300/1B24B4/000000?text=The+Picture+of+Dorian+Gray%0AJack+London&font=sans-serif
100000038, Crime and Punishment, Charles Baudelaire, Flammarion, 68.02, 1989, Sci-Fi, https://placehold.co/200x300/695ED2/000000?text=Crime+and+Punishment%0ACharles+Baudelaire&font=monospace
100000039, Foundation, James Joyce, Actes Sud, 689.99, 1996, Poetry, https://placehold.co/200x300/EBC924/000000?text=Foundation%0AJames+Joyce&font=cursive
100000040, War and Peace, Emily Brontë, Folio, 45.21, 1963, Horreur, https://placehold.co/200x300/25A2BC/000000?text=War+and+Peace%0AEmily+Bront%C3%AB&font=serif
100000041, Pride and Prejudice, Franz Kafka, Pocket, 152.76, 1981, Biography, https://placehold.co/200x300/31AE5A/000000?text=Pride+and+Prejudice%0AFranz+Kafka&font=monospace
100000042, Anna Karenina, Arthur Conan Doyle, Actes Sud, 35.91, 1956, Roman, https://placehold.co/200x300/6AF7D7/000000?text=Anna+Karenina%0AArthur+Conan+Doyle&font=arial
100000043, War and Peace, Emily Brontë, Gallimard, 88.59, 1979, Fantastique, https://placehold.co/200x300/DA78ED/000000?text=War+and+Peace%0AEmily+Bront%C3%AB&font=serif
100000044, Les Trois Mousquetaires, Miguel de Cervantes, Pocket, 22.19, 1984, Roman, https://placehold.co/200x300/273D61/000000?text=Les+Trois+Mousquetaires%0AMiguel+de+Cervantes&font=georgia
100000045, The Lord of the Rings, Oscar Wilde, Hachette, 86.31, 1993, Fantastique, https://placehold.co/200x300/527CBD/000000?text=The+Lord+of+the+Rings%0AOscar+Wilde&font=arial
100000046, Germinal, Fyodor Dostoevsky, Folio, 99.40, 1958, Horreur, https://placehold.co/200x300/F2A9D8/000000?text=Germinal%0AFyodor+Dostoevsky&font=times-new-roman
100000047, The Stranger, Victor Hugo, Hachette, 24.45, 1974, Poetry, https://placehold.co/200x300/87A94C/000000?text=The+Stranger%0AVictor+Hugo&font=fantasy
100000048, Frankenstein, Charles Baudelaire, Folio, 2220.42, 2016, Poetry, https://placehold.co/200x300/7B5AE5/000000?text=Frankenstein%0ACharles+Baudelaire&font=serif
100000049, The Iliad, Orson Scott Card, Flammarion, 67.59, 1970, Fantastique, https://placehold.co/200x300/7FB63A/000000?text=The+Iliad%0AOrson+Scott+Card&font=arial
100000050, Bel-Ami, Mark Twain, Flammarion, 9.01, 2010, Jeunesse, https://placehold.co/200x300/AC12E5/000000?text=Bel-Ami%0AMark+Twain&font=monospace
100000051, The Count of Monte Cristo, Bram Stoker, Hachette, 60.90, 1959, Sci-Fi, https://placehold.co/200x300/E9BC19/000000?text=The+Count+of+Monte+Cristo%0ABram+Stoker&font=cursive
100000052, One Hundred Years of Solitude, F. Scott Fitzgerald, Actes Sud, 68.65, 1979, Policier, https://placehold.co/200x300/C07542/000000?text=One+Hundred+Years+of+Solitude%0AF.+Scott+Fitzgerald&font=sans-serif
100000053, Anna Karenina, Emily Brontë, Pocket, 10.31, 1955, Biography, https://placehold.co/200x300/BE6979/000000?text=Anna+Karenina%0AEmily+Bront%C3%AB&font=georgia
100000054, To Kill a Mockingbird, Leon Tolstoy, Flammarion, 23.90, 1973, Roman, https://placehold.co/200x300/CA9446/000000?text=To+Kill+a+Mockingbird%0ALeon+Tolstoy&font=monospace
100000055, Fahrenheit 451, Harper Lee, Hachette, 1154.55, 2007, Roman, https://placehold.co/200x300/FB4DF0/000000?text=Fahrenheit+451%0AHarper+Lee&font=serif
100000056, Foundation, Arthur Conan Doyle, Actes Sud, 31.58, 2022, Policier, https://placehold.co/200x300/C5A12B/000000?text=Foundation%0AArthur+Conan+Doyle&font=arial
100000057, Moby-Dick, Mark Twain, Folio, 17.40, 1958, Essai, https://placehold.co/200x300/CFCCFB/000000?text=Moby-Dick%0AMark+Twain&font=georgia
100000058, Frankenstein, Guy de Maupassant, Folio, 1137.68, 2001, Policier, https://placehold.co/200x300/2D662E/000000?text=Frankenstein%0AGuy+de+Maupassant&font=cursive
100000059, Les Fleurs du mal, Jack London, Pocket, 72.18, 1967, Roman, https://placehold.co/200x300/AEB20E/000000?text=Les+Fleurs+du+mal%0AJack+London&font=fantasy
100000060, Dune, Albert Camus, Actes Sud, 32.25, 2005, Biography, https://placehold.co/200x300/FEAD44/000000?text=Dune%0AAlbert+Camus&font=serif
100000061, The Iliad, Charles Baudelaire, Pocket, 69.33, 1979, Essai, https://placehold.co/200x300/DA2CF8/000000?text=The+Iliad%0ACharles+Baudelaire&font=arial
100000062, Les Misérables, Emily Brontë, Pocket, 54.54, 1980, Romance, https://placehold.co/200x300/FE7E80/000000?text=Les+Mis%C3%A9rables%0AEmily+Bront%C3%AB&font=monospace
100000063, Ulysses, Victor Hugo, Flammarion, 24.44, 2008, Poetry, https://placehold.co/200x300/C72D09/000000?text=Ulysses%0AVictor+Hugo&font=georgia
100000064, Sense and Sensibility, Charles Baudelaire, Pocket, 71.63, 1973, Roman, https://placehold.co/200x300/EC36A2/000000?text=Sense+and+Sensibility%0ACharles+Baudelaire&font=sans-serif
100000065, Germinal, Miguel de Cervantes, Flammarion, 96.06, 2012, Roman, https://placehold.co/200x300/62BB07/000000?text=Germinal%0AMiguel+de+Cervantes&font=arial
100000066, The Chronicles of Narnia, Mary Shelley, Actes Sud, 89.22, 2024, Essai, https://placehold.co/200x300/F89771/000000?text=The+Chronicles+of+Narnia%0AMary+Shelley&font=monospace
100000067, Don Quixote, Aldous Huxley, Folio, 60.48, 2016, Fantastique, https://placehold.co/200x300/86269F/000000?text=Don+Quixote%0AAldous+Huxley&font=serif
100000068, Fahrenheit 451, George Orwell, Gallimard, 43.64, 1998, Poetry, https://placehold.co/200x300/6F72CF/000000?text=Fahrenheit+451%0AGeorge+Orwell&font=cursive
100000069, The Catcher in the Rye, Charles Baudelaire, Pocket, 62.25, 1983, Fantastique, https://placehold.co/200x300/4B8324/000000?text=The+Catcher+in+the+Rye%0ACharles+Baudelaire&font=georgia
100000070, It, Emily Brontë, Actes Sud, 61.72, 1972, Horreur, https://placehold.co/200x300/33E1F6/000000?text=It%0AEmily+Bront%C3%AB&font=sans-serif
100000071, Les Trois Mousquetaires, Ray Bradbury, Folio, 78.39, 1995, Sci-Fi, https://placehold.co/200x300/851C20/000000?text=Les+Trois+Mousquetaires%0ARay+Bradbury&font=arial
100000072, The Iliad, Antoine de Saint-Exupéry, Folio, 4.02, 1955, Roman, https://placehold.co/200x300/8BC785/000000?text=The+Iliad%0AAntoine+de+Saint-Exup%C3%A9ry&font=georgia
100000073, Anna Karenina, J.R.R. Tolkien, Flammarion, 963.03, 1964, Sci-Fi, https://placehold.co/200x300/8DDB42/000000?text=Anna+Karenina%0AJ.R.R.+Tolkien&font=fantasy
100000074, Moby-Dick, Antoine de Saint-Exupéry, Pocket, 69.83, 1966, Roman, https://placehold.co/200x300/424DD2/000000?text=Moby-Dick%0AAntoine+de+Saint-Exup%C3%A9ry&font=cursive
100000075, The Odyssey, Arthur Conan Doyle, Actes Sud, 94.37, 1982, Fantastique, https://placehold.co/200x300/035EA3/000000?text=The+Odyssey%0AArthur+Conan+Doyle&font=monospace
100000076, Dune, Charlotte Brontë, Actes Sud, 69.44, 2004, Fantastique, https://placehold.co/200x300/E3DC4F/000000?text=Dune%0ACharlotte+Bront%C3%AB&font=arial
100000077, The Stranger, Arthur Conan Doyle, Folio, 73.55, 1975, Biography, https://placehold.co/200x300/95E2E0/000000?text=The+Stranger%0AArthur+Conan+Doyle&font=serif
100000078, The Shining, Oscar Wilde, Actes Sud, 20.69, 1982, Horreur, https://placehold.co/200x300/41D2D3/000000?text=The+Shining%0AOscar+Wilde&font=times-new-roman
100000079, The Picture of Dorian Gray, Miguel de Cervantes, Pocket, 90.99, 2010, Romance, https://placehold.co/200x300/BECFD4/000000?text=The+Picture+of+Dorian+Gray%0AMiguel+de+Cervantes&font=sans-serif
100000080, Brave New World, Jack London, Actes Sud, 38.80, 1959, Poetry, https://placehold.co/200x300/EA6CD6/000000?text=Brave+New+World%0AJack+London&font=arial
100000081, The Count of Monte Cristo, Albert Camus, Folio, 85.77, 1975, Fantastique, https://placehold.co/200x300/147632/000000?text=The+Count+of+Monte+Cristo%0AAlbert+Camus&font=monospace
100000082, One Hundred Years of Solitude, Emily Brontë, Actes Sud, 96.88, 1963, Biography, https://placehold.co/200x300/E3DE08/000000?text=One+Hundred+Years+of+Solitude%0AEmily+Bront%C3%AB&font=cursive
100000083, Les Fleurs du mal, C.S. Lewis, Pocket, 76.76, 1974, Essai, https://placehold.co/200x300/845246/000000?text=Les+Fleurs+du+mal%0AC.S.+Lewis&font=serif
100000084, Don Quixote, Mark Twain, Actes Sud, 16.60, 1982, Fantastique, https://placehold.co/200x300/3893F2/000000?text=Don+Quixote%0AMark+Twain&font=monospace
100000085, Dracula, Jane Austen, Gallimard, 322.03, 1983, Sci-Fi, https://placehold.co/200x300/F897E0/000000?text=Dracula%0AJane+Austen&font=georgia
100000086, It, Mary Shelley, Folio, 34.99, 2019, Horreur, https://placehold.co/200x300/0AA637/000000?text=It%0AMary+Shelley&font=sans-serif
100000087, Crime and Punishment, Guy de Maupassant, Pocket, 81.79, 1967, Roman, https://placehold.co/200x300/A29BFC/000000?text=Crime+and+Punishment%0AGuy+de+Maupassant&font=arial
100000088, Dracula, Leon Tolstoy, Gallimard, 39.71, 2001, Jeunesse, https://placehold.co/200x300/1C19F0/000000?text=Dracula%0ALeon+Tolstoy&font=monospace
100000089, Fahrenheit 451, Charles Baudelaire, Flammarion, 790.49, 2025, Policier, https://placehold.co/200x300/4733C0/000000?text=Fahrenheit+451%0ACharles+Baudelaire&font=times-new-roman
100000090, Moby-Dick, Franz Kafka, Hachette, 70.01, 1970, Fantastique, https://placehold.co/200x300/19FD19/000000?text=Moby-Dick%0AFranz+Kafka&font=fantasy
100000091, Les Fleurs du mal, Charlotte Brontë, Flammarion, 19.87, 1956, Roman, https://placehold.co/200x300/ADD415/000000?text=Les+Fleurs+du+mal%0ACharlotte+Bront%C3%AB&font=cursive
100000092, Ulysses, Leon Tolstoy, Hachette, 988.82, 1960, Essai, https://placehold.co/200x300/FBA4E7/000000?text=Ulysses%0ALeon+Tolstoy&font=serif
100000093, The Lord of the Rings, Antoine de Saint-Exupéry, Pocket, 29.63, 1971, Poetry, https://placehold.co/200x300/A4C36D/000000?text=The+Lord+of+the+Rings%0AAntoine+de+Saint-Exup%C3%A9ry&font=sans-serif
100000094, The Iliad, Émile Zola, Gallimard, 35.74, 1975, Policier, https://placehold.co/200x300/16C16B/000000?text=The+Iliad%0A%C3%89mile+Zola&font=arial
100000095, To Kill a Mockingbird, Harper Lee, Actes Sud, 75.24, 1964, Essai, https://placehold.co/200x300/153A76/000000?text=To+Kill+a+Mockingbird%0AHarper+Lee&font=georgia
100000096, Sense and Sensibility, Bram Stoker, Folio, 79.42, 1968, Poetry, https://placehold.co/200x300/F25283/000000?text=Sense+and+Sensibility%0ABram+Stoker&font=monospace
100000097, Dune, Guy de Maupassant, Actes Sud, 1257.17, 2014, Roman, https://placehold.co/200x300/3EE486/000000?text=Dune%0AGuy+de+Maupassant&font=cursive
100000098, 1984, Fyodor Dostoevsky, Pocket, 43.03, 2006, Policier, https://placehold.co/200x300/D11976/000000?text=1984%0AFyodor+Dostoevsky&font=serif
100000099, Crime and Punishment, Albert Camus, Flammarion, 89.51, 2005, Sci-Fi, https://placehold.co/200x300/2E806A/000000?text=Crime+and+Punishment%0AAlbert+Camus&font=arial
100000100, It, Oscar Wilde, Actes Sud, 98.74, 1991, Horreur, https://placehold.co/200x300/8910BF/000000?text=It%0AOscar+Wilde&font=georgia
100000101, Anna Karenina, Jane Austen, Gallimard, 63.60, 1977, Romance, https://placehold.co/200x300/FFE663/000000?text=Anna+Karenina%0AJane+Austen&font=times-new-roman
"""

for line in data.splitlines():
    if not line.strip():
        continue

    fields = [x.strip() for x in line.split(",")]
    isbn = fields[0]

    stock = random.randint(2, 12)

    print(f"{isbn}, {stock}")