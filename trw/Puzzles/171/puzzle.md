# Puzzle #171

- author: Andrei N
- date: 2026-07-25
- msg_id: 01KYC32MFKD1B93VRMFWVPJAK8

Puzzle me this #171: Today you are challenged to build a behavioural recommendation engine for an e-commerce website. Your goal is to track how users interact with products, build a live interest profile, and use that profile to personalise what they see next.

You must:
- Track product page views
- Track clicks on products, categories, filters, and calls to action
- Measure how long a user spends viewing each product
- Track scroll depth on product pages
- Track products added to cart, removed from cart, and purchased
- Track repeated visits to the same product
- Store all behavioural events in a structured format
- Build a scoring algorithm that assigns interest points to products and categories
- Give stronger weight to high-intent actions such as adding to cart or revisiting a product
- Reduce scores over time so old behaviour becomes less important
- Generate a live customer interest profile
- Identify the user’s favourite categories, brands, price ranges, and product types
- Recommend products based on the profile
- Prevent already purchased or irrelevant products from dominating the recommendations
- Display a personalised “Recommended for You” section
- Add AI to generate a short explanation of the customer profile and improve recommendations when behavioural data is limited
- Make the system work for anonymous users using a session or browser ID
- Merge anonymous behaviour into the customer profile after login
- Store and process tracking data responsibly without collecting unnecessary personal information

Here's your clue: Do not build a recommendation system based only on what someone purchased. A user who studies one product for five minutes, returns twice, checks the reviews, and adds it to their cart is showing far more intent than someone who accidentally opened a page for three seconds. Your algorithm should understand the difference.
