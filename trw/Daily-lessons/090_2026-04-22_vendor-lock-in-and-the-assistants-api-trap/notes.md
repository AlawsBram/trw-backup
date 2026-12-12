# Vendor Lock-In And The Assistants API Trap - Guidance Professor, TRW AI-Automation (notes)

## The one idea
**The AI model is not your app. It's a part you can swap out, like a spark plug. Keep the memory, the files and the tools on your own server, so changing AI company is a one-line settings change and not a rewrite.**

## Pointers
- **Vendor lock-in** (being so tied to one company that leaving is painful or impossible) usually shows up suddenly: a **six-hour outage**, or an email saying the API you built on is being **deprecated** (shut down).
- When that happens you find out you **rented your architecture** (the overall design of your system) instead of building it.
- The biggest trap right now is **all-in-one proprietary APIs** (owned by one company and only working with that company), like the **OpenAI Assistants API**. It stores your chat history, your files and your tool logic all on OpenAI's servers.
  - The lesson came true fast. OpenAI announced in 2025 that the Assistants API would be shut down in **August 2026**, so anyone who built on it had to migrate.
- Beginners love these APIs because managing **chat history, database state and file storage** feels like a lot. "Send a message and it just remembers" feels like a cheat code. **It's a cage.**
- Using one of them means you **outsource your app's brain**:
  - Your users' chat history is **locked on their servers**.
  - Your system state is tied to **their format**.
  - They **double the price**? You pay it.
  - They **go down on Black Friday**? Your clients lose sales and you can only sit and refresh a status page.
  - You **can't move to Anthropic or DeepSeek**, because the other company can't see the memory that OpenAI is holding.
- **Architectural independence** is the fix. In a production system (one real customers depend on), the LLM (large language model, the AI that writes the text) is just a **replaceable reasoning engine**.
- **Own the state** (everything your app needs to remember):
  - **Memory**: save every message to **your own Postgres database** (a free, popular database).
  - **Files/knowledge**: **chunk** (cut into small pieces) the files yourself and store them in **your own vector database** (a database that finds text by meaning), not in the vendor's "knowledge" endpoint.
  - **Tools**: run your tools **on your own back end** (your server code), not wired into one model's special format.
- With this setup the model is a **dumb pipe**. Load the message and context from your database, package it, send it to the model, get the answer back, save the answer to your database.
- The payoff: if OpenAI goes down on a Tuesday, you change **one environment variable** (a setting stored outside the code, like `LLM_PROVIDER=anthropic`), redeploy, and **clients notice nothing**.
- **Amateurs** tie their code to whatever shiny feature is trending this month. **Operators** treat the LLM as a **contractor they hire to think** and keep everything else.

## Explained like you're 15
Think about your phone and your photos. Say you keep every photo only inside one app's cloud, the kind where you can't download them in bulk and they're stored in that app's own format. It's super easy: snap, and it's saved and sorted for you. Then the app doubles its price, or goes offline on your birthday, or announces it's closing next year. You can't just move to a different app, because your photos are stuck inside the old one. You never owned your photo album. You rented it.

The Assistants API is that photo app, but for a chatbot's memory. Every conversation your tutor bot has had, every file you gave it, and the way your tools are plugged in all live in OpenAI's "album." Switching to Claude or DeepSeek means starting from nothing, because they can't open OpenAI's album.

The smart way is to keep your photos on your own hard drive and use apps only to edit them. The app is the camera filter. Your hard drive is the album. In code, your own database is the album and the AI model is just the filter. Each time, you take the conversation out of your database, hand it to the model, get the reply, and put it back in your database.

So when one filter app dies, you open a different one and your photos are all still there. For a chatbot that means changing one setting from `openai` to `anthropic`, and your users never notice anything happened.

## The things to hunt
1. **Vendor-held memory**: any place where chat history lives only on the AI company's side (Assistants "threads", vendor "conversation IDs", ChatGPT custom GPTs). Move it into your own database.
2. **Vendor-held files**: client PDFs or notes uploaded to a vendor's file store or vector store. Keep the originals and the chunks yourself.
3. **Hard-coded provider**: the model name, API URL or SDK (the vendor's code library) written straight into your logic. Hide it behind one function plus an environment variable.
4. **Tools bound to one format**: tool code that only works through one vendor's function-calling setup. Run the tool yourself and pass in only the results.
5. **No fallback**: ask "if this provider is down for 6 hours right now, what happens?" If the answer is "everything breaks", add a second provider.
6. **Price exposure**: if one vendor doubled its price tomorrow, could you switch within a day? If not, you're locked in.
