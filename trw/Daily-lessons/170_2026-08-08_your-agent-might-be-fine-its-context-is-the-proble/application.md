# Application

The best way to apply this lesson is to run a **context preflight on the TitanStudy AI tutor** in n8n (flow.titanstudy.com) before even thinking about switching models. Export one real tutor execution into a JSON snapshot. Run `build/main.py` on it to see where the tokens go. In most tutor setups, the unbounded chat history and the raw search results stored in it are the biggest chunk. Then make five cuts:

1. **Remove** repeated and off-topic rules from the system message.
2. **Split** the tutor by subject with a Switch node, so each AI Agent sees only its own rules and 2 or 3 well-described tools.
3. **Cap** the chat memory at about 5 exchanges and add a short running summary.
4. **Filter** memories to the current subject.
5. **Lower** the vector store's Limit from 12 to 3.

Re-run the same 10 real student questions on the same model and compare pass scores, so you know whether the cleanup alone fixed it. The result should be a tutor that follows the "guide step by step, don't give the answer" rule more reliably, responds faster, and costs far less per message (about 18,000 tokens down to about 500 in the worked sample). You also get a monthly audit checklist (`build/context-preflight-checklist.md`) that you can later sell to agency clients as a retainer item.
