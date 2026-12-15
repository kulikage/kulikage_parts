# Kulikage Parts

GitHub Pages serves the committed HTML. Edit products.json for engine coverage, part numbers, connector diagrams and positions. Each pair is the percent location of the printed position number, measured from the top left. The number of points determines the seal count. EUR and USD are reserved for future prices. All current sales use manual quotes.

Edit _build/copy.txt (EN, FR, DE, RO, PL, IT), templates and _build/build.py, then run

    python3 _build/build.py
    python3 _build/check.py
    node --check assets/js/main.js

The generator uses the Python standard library. The link checker also needs lxml. Commit regenerated pages and sitemap together. The finder reads the generated cards directly. Keep the diagram filenames case sensitive, particularly M9R.jpg.

The English support pages cover shipping, privacy, field notes, Duster clips and R&D. WhatsApp and kit counts come from assets/WholesalePilotCatalog.pdf. Check the pilot catalog separately when terms change. Do not publish identifying customer details or testimonials without permission. The order form uses Formspree. Test delivery separately with an authorized test submission.
