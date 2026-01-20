"""
Description :
-----------
Ce script envoie un email de confirmation d'achat en utilisant Flask-Mail.
Il effectue les opérations suivantes :
 - Crée le message e-mail avec un corps HTML stylisé incluant les détails de la commande.
 - Parcourt la liste des livres pour générer une "carte" affichant les informations de chaque livre.
 - Envoie l’e-mail via l'objet mail passé en paramètre.

Fonctions principales :
   - sendemail(mail, email, books, delivery_date) : Envoie un email de confirmation d'achat.
"""

from flask_mail import Message


def sendemail(mail, email, books, delivery_date):
    try:
        msg = Message("Confirmation of purchase", recipients=[email])
        # Construction du corps HTML de l'e-mail avec le CSS inline
        html_body = """
        <!DOCTYPE html>
        <html>
        <head>
          <meta charset="UTF-8">
          <title>Purchase Confirmation</title>
          <style>
            body {
              font-family: Arial, sans-serif;
              background-color: #f9f9f9;
              margin: 0;
              padding: 0;
            }
            .container {
              background-color: #ffffff;
              max-width: 600px;
              margin: 20px auto;
              border: 1px solid #ddd;
              box-shadow: 0 2px 4px rgba(0,0,0,0.1);
              padding: 20px;
            }
            .header {
              text-align: center;
              padding-bottom: 10px;
              border-bottom: 1px solid #ddd;
            }
            .delivery-date {
              text-align: center;
              margin-top: 10px;
              font-style: italic;
            }
            .book-card {
              display: flex;
              margin: 15px 0;
              padding-bottom: 15px;
              border-bottom: 1px solid #eee;
            }
            .book-cover img {
              max-width: 120px;
              margin-right: 15px;
              border: 1px solid #ccc;
            }
            .book-details p {
              margin: 4px 0;
            }
          </style>
        </head>
        <body>
          <div class="container">
            <div class="header">
              <h2>Thank you for your purchase!</h2>
              <p>Your order details are below:</p>
            </div>
            <div class="delivery-date">
              <p><strong>Delivery Date:</strong> """ + str(delivery_date) + """</p>
            </div>
        """
        # Génération des "cartes" pour chaque livre
        for book in books:
            cover = book.get('cover') or book.get('couverture') or "https://via.placeholder.com/120x160?text=No+Image"
            html_body += f"""
            <div class="book-card">
              <div class="book-cover">
                <img src="{cover}" alt="Cover of {book.get('title', 'N/A')}" />
              </div>
              <div class="book-details">
                <p><strong>Title:</strong> {book.get('title', 'N/A')}</p>
                <p><strong>Author:</strong> {book.get('author', 'N/A')}</p>
                <p><strong>Publisher:</strong> {book.get('publisher', 'N/A')}</p>
                <p><strong>Year:</strong> {book.get('year', 'N/A')}</p>
                <p><strong>Genre:</strong> {book.get('genre', 'N/A')}</p>
                <p><strong>ISBN:</strong> {book.get('isbn', 'N/A')}</p>
                <p><strong>Price:</strong> ${book.get('price', 'N/A')}</p>
                <p><strong>Quantity:</strong> {book.get('quantity', 1)}</p>
              </div>
            </div>
            """
        html_body += """
          </div>
        </body>
        </html>
        """
        msg.html = html_body
        mail.send(msg)
        return 'Email sent successfully', 200
    except Exception as e:
        return f'Error sending email: {str(e)}', 500
